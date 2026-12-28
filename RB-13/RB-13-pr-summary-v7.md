# RB-13 — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — список активних кімнат (`GET /api/rooms`) і їх наповнення

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore` як singleton; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`. Хендлер `ListActiveAsync` повертає список `RoomResponse`; для порожнього `Color` підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий файл. Колекція `rooms`; у конструкторі створюється індекс `ix_rooms_active_capacity` (`IsActive`, `Capacity`). Методи `FindByIdAsync` і `ListActiveAsync` (лише `IsActive`, сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (Mongo-документ) | Новий файл. Поля `Id` (за замовчуванням новий GUID), `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий record з полями `Id`, `Name`, `Capacity`, `Color`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. `ApplyAsync` записує 5 кімнат: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. Наявним кімнатам з такою самою назвою оновлює `Capacity`, `IsActive`, `Color`. Після застосування записує маркер `rooms-mockup-v2` у колекцію `_seeds`; якщо маркер уже є, seed не виконується. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (Mongo-документ) | Новий файл. Документ маркера seed: `Id`, `AppliedAt`. |

### Backend — створення бронювання (`POST /api/bookings`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` реєструє `BookingOptions`, `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` і описом відповідей 201/400/401/404/409/422. `CreateAsync` повертає 400 `INVALID_REQUEST` для відсутнього тіла, 401 `UNAUTHENTICATED` без ідентифікатора користувача, 201 з `Location` `/api/bookings/{id}` при успіху. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно перевіряє: структуру запиту (400), наявність кімнати (404 `ROOM_NOT_FOUND`), її активність (422 `ROOM_INACTIVE`), правила `ValidateBusiness` (422), ліміт активних броней (422 `ACTIVE_BOOKING_LIMIT`), перетин інтервалів (409 `ROOM_UNAVAILABLE`). Потім зберігає бронювання зі статусом `Confirmed` і `Version = 1`. `LogRejected` логує відмови. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий record відповіді з 16 полями бронювання; метод `From(BookingDocument)` позначає дати як UTC. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure` перевіряє UUID кімнати, наявність `attendeeCount`, `date`, `startTime`, `endTime` і формат дати/часу (`INVALID_REQUEST`). `ValidateBusiness` обрізає пробіли в `title` і `description` та повертає коди `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`, `INVALID_TIME_RANGE`, `OUTSIDE_OFFICE_HOURS` (зокрема субота й неділя), `OUTSIDE_BOOKING_WINDOW`. Помилки полів збираються разом, `code` — перша знайдена. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг | Новий файл. Клас секції `Booking` зі значеннями за замовчуванням, що збігаються з `appsettings.json`. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking`: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` перетворює офісні дату (`yyyy-MM-dd`) і час (`HH:mm`) на UTC та відхиляє час, неіснуючий у часовому поясі; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл. Тести `ValidateStructure` (конвертація Warsaw → UTC, некоректний `roomId`) і `ValidateBusiness` (обрізання `title`, порожній `description`, відсутній і задовгий `title`, місткість, інтервали, офісні години, вихідний, мінімальний час до початку). |

### Backend — збереження бронювань

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий файл. Колекція `bookings` з індексами `ix_bookings_room_status_time` і `ix_bookings_owner_active`. `InsertAsync` додає запис; `CountActiveAsync` рахує `Confirmed`-броні власника з `EndAt` пізніше поточного часу; `HasOverlapAsync` шукає перетин із `Confirmed`-бронями кімнати. За коментарем у коді, перевірка і вставка виконуються без транзакції. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (Mongo-документ) | Новий файл. Поля власника, кімнати, змісту, часу, `Status`, `Version`, аудиту та скасування (`CancelledAt`, `CancelledBy`, `CancellationReason`). Константи `BookingStatuses`: `Confirmed`, `Cancelled`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Модальна форма «Нове бронювання»: при відкритті скидає поля, завантажує активні кімнати й вибирає першу. Початкові значення: 2 учасники, сьогоднішня офісна дата, 10:00–11:00. `onSubmit` запускає `validateCreateForm`, викликає `createBooking` і показує помилки біля полів або в банері. Під час надсилання поля й кнопки заблоковані. Для `title` задано `maxLength={140}`. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація) | Новий файл. `validateCreateForm` перевіряє кімнату, назву (до 100 символів), опис (до 1000), кількість учасників (від 1 до місткості) та заповненість дати й часу. `mapCreateApiErrors` переносить помилки API для `title`, `attendeeCount`, `roomId` до полів; для переліку кодів або без зіставлених полів повертає код у `banner`. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` (поточна дата в `OFFICE_TZ`), `toHHmm` (обрізає час до `HH:mm`), `formatOfficeRange` (дата й інтервал бронювання в офісному часі). |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. Показує назву кімнати з кольоровим маркером. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий файл. Модальне вікно із заголовком, вмістом, необов'язковим `footer` і параметром `wide`; закривається через Escape, клік по фону або кнопку «×». |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку замінено на кнопку «＋ Нове бронювання», порожній стан, список створених броней і `CreateBookingModal`. `onCreated` закриває форму, додає бронювання на початок списку й показує повідомлення «Бронювання створено ✓» на 3,2 с. Список зберігається лише у стані сторінки: `GET /api/bookings` ще немає. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Підключено `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature`; під час старту викликається `MockupRoomsSeed.ApplyAsync`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади HTTP-запитів) | Додано приклади `GET /api/rooms` і `POST /api/bookings`. |
