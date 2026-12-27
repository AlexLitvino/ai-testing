# RB-13 — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — endpoint створення бронювання (POST /api/bookings)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` прив'язує `BookingOptions` до секції конфігурації та реєструє `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` та описом відповідей `201`, `400`, `401`, `404`, `409`, `422`. Хендлер `CreateAsync` повертає `400 INVALID_REQUEST` для порожнього тіла, `401 UNAUTHENTICATED` без claim `NameIdentifier`, помилку сервісу з його статусом або `201 Created` з бронюванням. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно виконує: `ValidateStructure` (`400`), пошук кімнати (`404 ROOM_NOT_FOUND`), перевірку `IsActive` (`422 ROOM_INACTIVE`), `ValidateBusiness` (`422`), ліміт активних бронювань власника (`422 ACTIVE_BOOKING_LIMIT`), перетин інтервалів (`409 ROOM_UNAVAILABLE`). Після перевірок зберігає `BookingDocument` зі статусом `Confirmed` і `Version = 1` та повертає `BookingResponse`. `LogRejected` логує відхилення: з `ownerId` і кількістю полів, якщо є `FieldErrors`, інакше лише з текстом помилки. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий файл. Record із полями бронювання, включно зі `Status`, `Version`, датами створення/оновлення та полями скасування. Метод `From` мапить `BookingDocument` і позначає дати як UTC. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure` перевіряє UUID кімнати, наявність `attendeeCount`, `date`, `startTime`, `endTime` і парсить дату й час; помилки мають код `INVALID_REQUEST`. `ValidateBusiness` обрізає пробіли в назві й описі (порожній опис стає `null`) і перевіряє: назву (`TITLE_REQUIRED`, `TITLE_TOO_LONG`), опис (`DESCRIPTION_TOO_LONG`), учасників (`ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`), крок і тривалість (`INVALID_TIME_RANGE`), вихідні й офісні години (`OUTSIDE_OFFICE_HOURS`), мінімальний час до початку й горизонт (`OUTSIDE_BOOKING_WINDOW`). Помилки полів накопичуються, а код відповіді береться з першої. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг (options-клас) | Новий файл. Налаштування секції `Booking` зі значеннями за замовчуванням: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими ключами й значеннями, що й у `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` парсить `yyyy-MM-dd` і `HH:mm` у заданому часовому поясі та конвертує в UTC, повертаючи помилку для неіснуючого локального часу; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тестових методів для `BookingCreateValidation`: конвертація часу Варшави в UTC, некоректний `roomId`, обрізання назви й порожній опис, відсутня й задовга назва, перевищення місткості, некоректні інтервали, вихідний день, старт у межах 30 хв від поточного часу. |

### Backend — збереження бронювань

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Поля бронювання: власник, кімната, назва, опис, кількість учасників, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`/`UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason`. Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий файл для колекції `bookings`. У конструкторі створює індекси `ix_bookings_room_status_time` та `ix_bookings_owner_active`. `InsertAsync` додає документ; `CountActiveAsync` рахує `Confirmed`-бронювання власника з `EndAt` пізніше поточного часу; `HasOverlapAsync` шукає `Confirmed`-бронювання кімнати, що перетинається з інтервалом. За коментарем у коді, перевірка і вставка виконуються без транзакції. |

### Backend — список активних кімнат (GET /api/rooms)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`. Хендлер `ListActiveAsync` повертає активні кімнати, підставляючи колір `#6b7280`, якщо він порожній. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий файл. Record `RoomResponse` із полями `Id`, `Name`, `Capacity`, `Color`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Поля `Id`, `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий файл для колекції `rooms`. Створює індекс `ix_rooms_active_capacity`; `FindByIdAsync` шукає кімнату за id, `ListActiveAsync` повертає активні кімнати, відсортовані за назвою. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. `ApplyAsync` одноразово, за маркером `rooms-mockup-v2` у колекції `_seeds`, додає або оновлює за назвою п'ять кімнат: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні, Онікс (6) — неактивна. Помилка дубліката маркера перехоплюється. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Маркер застосованого seed із полями `Id` та `AppliedAt`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Модальна форма «Нове бронювання» з полями кімнати, назви, опису, учасників, дати, початку й кінця. При відкритті скидає стан, завантажує кімнати через `listActiveRooms` і вибирає першу; початкові значення — 2 учасники, сьогоднішня офісна дата, 10:00–11:00. `onSubmit` запускає `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері. Під час запиту поля й кнопки деактивовані, а закриття заблоковане. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація форми) | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (до 100 символів), опис (до 1000), учасників (ціле число від 1 до місткості) і заповненість дати й часу. `mapCreateApiErrors` переносить у поля помилки `title`, `attendeeCount`, `roomId`; для переліку кодів (зокрема `ROOM_UNAVAILABLE`, `ACTIVE_BOOKING_LIMIT`, `INVALID_TIME_RANGE`) або за відсутності таких полів повертає код помилки як текст банера. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) та `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` повертає поточну дату в офісному часовому поясі, `toHHmm` скорочує час до `HH:mm`, `formatOfficeRange` форматує дату та інтервал бронювання в `OFFICE_TZ`. |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. Показує назву кімнати з кольоровою міткою; використовується у формі та на сторінці бронювань. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий файл. Модальне вікно із заголовком, вмістом, необов'язковим футером і режимом `wide`; викликає `onClose` за Escape, кліком на фон і кнопкою «×». |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» видалено. Додано кнопку «＋ Нове бронювання», що відкриває `CreateBookingModal`, порожній стан і список створених бронювань (назва, кімната, час, учасники, мітка «Підтверджено»). Після створення `onCreated` закриває форму, додає запис на початок списку й на 3,2 с показує toast «Бронювання створено ✓». Список зберігається лише у стані сторінки; за коментарем у коді, `GET /api/bookings` ще немає. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Підключено `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature`; під час старту застосунку викликається `MockupRoomsSeed.ApplyAsync`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади запитів) | Додано приклади `GET /api/rooms` і `POST /api/bookings`. |
