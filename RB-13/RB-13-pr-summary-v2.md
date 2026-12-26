# RB-13 — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: `feature/RB-13-create-room-booking` → `main`  
Змінених файлів: 27

## Змінені файли:

### Backend — створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` реєструє `BookingOptions`, `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` і описом відповідей 201/400/401/404/409/422. Хендлер `CreateAsync`: порожній request → 400 `INVALID_REQUEST`; немає `NameIdentifier` у principal → 401 `UNAUTHENTICATED`; помилка сервісу → JSON з його статус-кодом; успіх → `201 Created` з `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно виконує: `ValidateStructure` (400); пошук кімнати (`ROOM_NOT_FOUND`, 404); перевірку `IsActive` (`ROOM_INACTIVE`, 422); `ValidateBusiness` (422); `CountActiveAsync` проти `ActiveBookingLimit` (`ACTIVE_BOOKING_LIMIT`, 422); `HasOverlapAsync` (`ROOM_UNAVAILABLE`, 409); вставку `BookingDocument` зі статусом `Confirmed` і `Version = 1` (201). `LogRejected` логує відмови: за наявності `FieldErrors` — owner і кількість полів, інакше — текст помилки. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/валідація | Новий файл. `ValidateStructure`: GUID у `roomId`, наявність `attendeeCount`, `date`, `startTime`, `endTime`, розбір дати й часу в UTC; помилки — `INVALID_REQUEST`. `ValidateBusiness`: trim і довжина назви (`TITLE_REQUIRED`, `TITLE_TOO_LONG`) та опису (`DESCRIPTION_TOO_LONG`, порожній → `null`); кількість учасників (`ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`); крок і тривалість (`INVALID_TIME_RANGE`); вихідні та офісні години (`OUTSIDE_OFFICE_HOURS`); мінімальний час до початку й горизонт (`OUTSIDE_BOOKING_WINDOW`). Помилки полів накопичуються, `code` відповіді — перший зафіксований. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | сервіс доступу до даних | Новий файл. Колекція `bookings`; у конструкторі створюються індекси `ix_bookings_room_status_time` і `ix_bookings_owner_active`. Методи: `InsertAsync`; `CountActiveAsync` (`Confirmed` з `EndAt > nowUtc`); `HasOverlapAsync` (`Confirmed` тієї ж кімнати, `StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`). Коментар у коді зазначає, що перевірка та вставка виконуються без транзакції. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель | Новий файл. Mongo-документ бронювання: власник, кімната, назва, опис, учасники, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`/`UpdatedAt`, `CancelledAt`/`CancelledBy`/`CancellationReason`. Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/DTO | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі JSON-поля. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/DTO | Новий файл. Record із полями бронювання та метод `From(BookingDocument)`, який позначає дати як UTC. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` розбирає `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає дату в заданому часовому поясі. |

### Backend — конфігурація бронювання та підключення

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг | Новий файл. Параметри секції `Booking` із типовими значеннями: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими значеннями, що й типові в `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг/точка входу | Додано `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature` і виклик `MockupRoomsSeed.ApplyAsync` під час старту застосунку. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs/приклади HTTP-запитів | Додано приклади `GET /api/rooms` і `POST /api/bookings`. |

### Backend — кімнати

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. Реєстрація `RoomStore` і `GET /api/rooms` з `RequireAuthorization()`: повертає активні кімнати; для порожнього кольору підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | сервіс доступу до даних | Новий файл. Колекція `rooms`, індекс `ix_rooms_active_capacity`, методи `FindByIdAsync` і `ListActiveAsync` (сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель | Новий файл. Mongo-документ кімнати: `Id`, `Name`, `Capacity`, `IsActive`, `Color`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/DTO | Новий файл. Record `RoomResponse(Id, Name, Capacity, Color)`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. Сід `rooms-mockup-v2`: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. Якщо в `_seeds` є маркер, сід не виконується; інакше кімнати вставляються або оновлюються за назвою, після чого записується маркер. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель | Новий файл. Документ маркера сіду: `Id`, `AppliedAt`. |

### Backend — тести

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл. Тести `ValidateStructure` (конвертація часу Warsaw → UTC, некоректний `roomId`) і `ValidateBusiness` (trim назви та порожній опис, відсутня й задовга назва, перевищення місткості, некоректні інтервали, вихідний день, старт у межах 30-хвилинного lead time). |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Модальна форма «Нове бронювання». Під час відкриття скидає поля (2 учасники, офісне «сьогодні», 10:00–11:00), завантажує кімнати й вибирає першу. Поля: кімната, назва (`maxLength` 140), опис, учасники, дата, початок і кінець (`step` 900). `onSubmit` викликає `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері. Під час запиту поля й кнопки заблоковані, а закриття модалки вимкнене. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта/валідація | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (до 100 символів), опис (до 1000), учасників (ціле від 1 до місткості), заповненість дати й часу. `mapCreateApiErrors` переносить у поля помилки `title`, `attendeeCount`, `roomId`; для переліку кодів (зокрема `ROOM_UNAVAILABLE`, `ACTIVE_BOOKING_LIMIT`, `INVALID_TIME_RANGE`) або без зіставлених полів повертає `code` як текст банера. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` (поточна дата в `OFFICE_TZ`), `toHHmm` (обрізання часу до `HH:mm`), `formatOfficeRange` (дата й інтервал у `OFFICE_TZ`). |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. Назва кімнати з кольоровим маркером. |
| `frontend/src/features/bookings/index.ts` | експорт модуля | Новий файл. Реекспорт `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типів `Booking`, `Room`. |

### Frontend — сторінка та спільний UI

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент/сторінка | Заглушку «Розділ у розробці» замінено на кнопку «＋ Нове бронювання», `CreateBookingModal`, порожній стан і список створених бронювань. Список зберігається лише у стані сторінки (`created`), без запиту `GET /api/bookings`. Після створення модалка закривається, а toast «Бронювання створено ✓» показується 3200 мс. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий файл. Спільна модалка з `title`, `children`, `footer`, `wide`, `onClose`; закривається через Escape, клік по фону та кнопку «×». |
