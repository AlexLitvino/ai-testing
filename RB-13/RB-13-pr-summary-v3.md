# RB-13 — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` реєструє `BookingOptions` (секція `Booking`), `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` і задекларованими відповідями 201/400/401/404/409/422. `CreateAsync`: порожнє тіло → 400 `INVALID_REQUEST`; немає `ClaimTypes.NameIdentifier` → 401 `UNAUTHENTICATED`; успіх → 201 з `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип | Новий DTO запиту з nullable-полями `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; невідомі JSON-поля заборонено через `JsonUnmappedMemberHandling.Disallow`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий сервіс. Порядок у `CreateAsync`: `ValidateStructure` (400) → пошук кімнати (`ROOM_NOT_FOUND`, 404) → `IsActive` (`ROOM_INACTIVE`, 422) → `ValidateBusiness` (422) → `CountActiveAsync` проти `ActiveBookingLimit` (`ACTIVE_BOOKING_LIMIT`, 422) → `HasOverlapAsync` (`ROOM_UNAVAILABLE`, 409) → вставка `BookingDocument` зі статусом `Confirmed` і `Version = 1` (201). `LogRejected` логує відмови: з `fieldErrors` — `ownerId` і кількість полів, без них — лише повідомлення. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure`: `roomId` має бути GUID; `attendeeCount`, `date`, `startTime`, `endTime` обов'язкові; дата й час конвертуються в UTC; помилки мають код `INVALID_REQUEST`. `ValidateBusiness`: trim назви й опису, порожній опис → `null`, довжина рахується в рунах; коди `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`, `INVALID_TIME_RANGE` (крок і тривалість), `OUTSIDE_OFFICE_HOURS` (вихідні та робочі години), `OUTSIDE_BOOKING_WINDOW` (мінімальний lead і горизонт). Помилки полів накопичуються в `fieldErrors`, а `code` відповіді — код першої з них. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | сервіс/доступ до даних (MongoDB) | Новий файл. Колекція `bookings`; у конструкторі створюються індекси `ix_bookings_room_status_time` і `ix_bookings_owner_active`. `InsertAsync`; `CountActiveAsync` (статус `Confirmed`, `EndAt` пізніше за `nowUtc`); `HasOverlapAsync` (та сама кімната, `Confirmed`, `StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`). Коментар у коді зазначає check-then-insert без транзакції. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель (MongoDB) | Новий документ: `Id` (GUID-рядок), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason`. Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип | Новий record відповіді з тими самими полями, що й `BookingDocument`; `From` позначає дати як UTC. |

### Backend — кімнати

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`, що повертає активні кімнати; для порожнього кольору підставляється `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | сервіс/доступ до даних (MongoDB) | Новий файл. Колекція `rooms`, індекс `ix_rooms_active_capacity`; методи `FindByIdAsync` і `ListActiveAsync` (лише `IsActive`, сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель (MongoDB) | Новий документ: `Id`, `Name`, `Capacity`, `IsActive`, `Color` (default `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип | Новий record `RoomResponse(Id, Name, Capacity, Color)`. |

### Backend — seed кімнат

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. `ApplyAsync` один раз на базу (маркер `rooms-mockup-v2` у колекції `_seeds`) додає або оновлює за назвою 5 кімнат: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. ID нових кімнат генеруються через `Guid.NewGuid()`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель (MongoDB) | Новий документ маркера сіду: `Id`, `AppliedAt`. |

### Backend — офісний час, конфігурація, запуск

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` парсить `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг | Новий клас налаштувань із defaults: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими значеннями, що й defaults у `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (запуск застосунку) | Додано `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature` і виклик `MockupRoomsSeed.ApplyAsync` під час старту, без умови на середовище. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади HTTP-запитів) | Додано приклади `GET /api/rooms` і `POST /api/bookings`. |

### Backend — тести

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тест-методів на `BookingCreateValidation`: конвертація часу Warsaw → UTC, невалідний `roomId`, trim назви й порожній опис, відсутня та задовга назва, перевищення місткості, некоректні інтервали й години, вихідний день, lead-вікно 30 хв. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Нова модалка «Нове бронювання». Під час відкриття скидає форму (2 учасники, сьогоднішня офісна дата, 10:00–11:00), завантажує кімнати й обирає першу. Поля: кімната, назва (`maxLength` 140), опис, учасники, дата, початок і кінець (`step` 900). Submit: `validateCreateForm` → `createBooking` → `onCreated`; помилки показуються біля полів або в банері. Під час запиту поля й кнопки форми `disabled`, закриття заблоковане, текст кнопки — «Бронюю…». |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація) | Новий файл. `validateCreateForm` перевіряє кімнату, назву (до 100), опис (до 1000), учасників (ціле ≥ 1, не більше місткості) і заповненість дати й часу. `mapCreateApiErrors` переносить до полів лише помилки `title`, `attendeeCount`, `roomId`; для переліку кодів (зокрема `ROOM_UNAVAILABLE`, `ACTIVE_BOOKING_LIMIT`, `OUTSIDE_BOOKING_WINDOW`) або за відсутності цих полів повертає в банер сам код помилки. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday`, `toHHmm`, `formatOfficeRange` — форматування дат і часу в `OFFICE_TZ`. |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий компонент: назва кімнати з кольоровим маркером. |
| `frontend/src/features/bookings/index.ts` | конфіг (публічні експорти модуля) | Новий файл. Реекспортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |

### Frontend — сторінка та спільний UI

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено на кнопку «＋ Нове бронювання», порожній стан і список створених броней (назва, кімната, час, учасники, «Підтверджено»). Список зберігається лише у стані сторінки (`created`). Після створення модалка закривається й на 3,2 с з'являється toast «Бронювання створено ✓». |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий спільний компонент діалогу: заголовок, вміст, опційний `footer`, `wide`; закриття через Escape, клік по фону або кнопку «×». |
