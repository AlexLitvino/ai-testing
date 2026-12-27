# `RB-13` — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — endpoint створення бронювання `POST /api/bookings`

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` реєструє `BookingOptions` (секція `Booking`), `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` та описом відповідей 201/400/401/404/409/422. Хендлер `CreateAsync`: порожнє тіло → 400 `INVALID_REQUEST`; немає `NameIdentifier` у claims → 401 `UNAUTHENTICATED`; помилка сервісу → JSON з кодом статусу від сервісу; успіх → 201 з `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий клас запиту з nullable-полями `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`. Атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля в JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий record відповіді з 16 полями бронювання, включно з `Status`, `Version` і полями скасування. Метод `From(BookingDocument)` копіює поля й позначає дати як UTC. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий сервіс, метод `CreateAsync`. Порядок кроків: `ValidateStructure` (400) → пошук кімнати (404 `ROOM_NOT_FOUND`) → `IsActive` (422 `ROOM_INACTIVE`) → `ValidateBusiness` (422) → ліміт активних броней (422 `ACTIVE_BOOKING_LIMIT`) → перетин інтервалів (409 `ROOM_UNAVAILABLE`) → збереження зі статусом `Confirmed`, `Version = 1` (201). `LogRejected` логує відмови: за наявності `FieldErrors` — `ownerId` і кількість полів, інакше — текст повідомлення. |

### Backend — правила валідації бронювання та офісний час

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure`: `roomId` має бути GUID, `attendeeCount`, `date`, `startTime`, `endTime` обов'язкові; дата й час переводяться в UTC; помилки — `INVALID_REQUEST`. `ValidateBusiness`: назва й опис обрізаються через `Trim`, порожній опис стає `null`, довжина рахується в Unicode-символах (runes); коди `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE` (< 1), `CAPACITY_EXCEEDED`, `INVALID_TIME_RANGE` (крок і тривалість), `OUTSIDE_OFFICE_HOURS` (вихідні та години), `OUTSIDE_BOOKING_WINDOW` (мінімальний запас часу й горизонт). Помилки полів накопичуються, у `code` потрапляє перша. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг (options-клас) | Новий клас зі значеннями за замовчуванням: зона `Europe/Warsaw`, години `09:00`–`18:00`, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з усіма параметрами `BookingOptions`; значення збігаються зі значеннями за замовчуванням у класі. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий статичний клас. `TryParseOfficeInstant` розбирає `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і повертає UTC. `ToMinutes` переводить `HH:mm` у хвилини, `OfficeDateString` повертає дату в зоні офісу. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тест-методів для `BookingCreateValidation`: переведення варшавського часу в UTC, некоректний `roomId`, обрізання назви й порожній опис, відсутня та задовга назва (101 символ), перевищення місткості, некоректні інтервали, вихідний день, старт у межах 30-хвилинного запасу. |

### Backend — збереження бронювань у MongoDB

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB-документ) | Новий документ бронювання: власник, кімната, назва, опис, кількість учасників, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, часові мітки та поля `CancelledAt`, `CancelledBy`, `CancellationReason`. Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий клас для колекції `bookings`. У конструкторі створює індекси `ix_bookings_room_status_time` і `ix_bookings_owner_active`. Методи: `InsertAsync`; `CountActiveAsync` — `Confirmed`-броні власника з `EndAt` пізніше поточного часу; `HasOverlapAsync` — `Confirmed`-броні кімнати, що перетинають інтервал (`StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`). Коментар у коді зазначає, що перевірка й вставка виконуються без транзакції. |

### Backend — список активних кімнат `GET /api/rooms` і початкові дані

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`. `ListActiveAsync` повертає активні кімнати; для порожнього кольору підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий record: `Id`, `Name`, `Capacity`, `Color`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB-документ) | Новий документ кімнати: `Id` (GUID-рядок), `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий клас для колекції `rooms`. У конструкторі створює індекс `ix_rooms_active_capacity`. Методи: `FindByIdAsync` і `ListActiveAsync` (лише `IsActive`, сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий seed `rooms-mockup-v2` з 5 кімнат: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. `ApplyAsync` пропускає виконання, якщо маркер уже є в `_seeds`; наявні кімнати шукає за назвою й оновлює, відсутні вставляє з новим GUID; дублікат маркера ігнорує. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB-документ) | Новий документ-маркер застосованого seed: `Id`, `AppliedAt`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий модальний компонент «Нове бронювання». При відкритті скидає форму, завантажує кімнати через `listActiveRooms` і вибирає першу; початкові значення: 2 учасники, сьогоднішня дата офісу, `10:00`–`11:00`. Поля: кімната, назва (`maxLength` 140), опис, учасники, дата, початок і кінець (`step` 900 с). Під час надсилання спершу виконує `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері, для решти помилок — банер «Мережева помилка…». Поки запит виконується, поля, кнопки форми та закриття вікна заблоковані. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація форми) | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (обов'язкова, до 100 символів), опис (до 1000), кількість учасників (ціле число від 1 до місткості), заповненість дати й часу. `mapCreateApiErrors` переносить до полів лише помилки `title`, `attendeeCount`, `roomId`; для 8 перелічених кодів або за відсутності помилок цих полів повертає код помилки як текст банера. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` повертає сьогоднішню дату в зоні `OFFICE_TZ`, `toHHmm` обрізає значення часу до `HH:mm`, `formatOfficeRange` форматує дату й інтервал бронювання (підпис дати в локалі `uk-UA`). |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий компонент: кольоровий маркер і назва кімнати. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий базовий компонент модального вікна: заголовок, вміст, необов'язковий `footer`, широкий варіант `wide`. Викликає `onClose` за `Escape`, натисканням на фон і кнопкою «×»; має `role="dialog"` та `aria-modal`. |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено. Додано кнопку «＋ Нове бронювання», яка відкриває `CreateBookingModal`, порожній стан і список створених броней (назва, кімната, інтервал, кількість учасників, мітка «Підтверджено»). Після створення вікно закривається, запис додається на початок списку, на 3,2 с з'являється повідомлення «Бронювання створено ✓». Список зберігається лише в стані сторінки, без завантаження з API. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Підключено `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature`. Після `builder.Build()` під час старту викликається `MockupRoomsSeed.ApplyAsync`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади HTTP-запитів) | Додано приклади запитів `GET /api/rooms` і `POST /api/bookings` з тілом. |
