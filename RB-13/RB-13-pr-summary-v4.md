# `RB-13` — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — endpoint створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` прив'язує `BookingOptions` до секції конфігурації та реєструє `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` і описом відповідей 201/400/401/404/409/422. Обробник `CreateAsync`: порожнє тіло → 400 `INVALID_REQUEST`; немає `ClaimTypes.NameIdentifier` → 401 `UNAUTHENTICATED`; помилка сервісу → JSON з його статусом; успіх → 201 з `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий файл. Record із 16 полями бронювання; метод `From(BookingDocument)` копіює поля та позначає дати як UTC через `DateTime.SpecifyKind`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно виконує: `ValidateStructure` (400), пошук кімнати (404 `ROOM_NOT_FOUND`), перевірку `IsActive` (422 `ROOM_INACTIVE`), `ValidateBusiness` (422), порівняння `CountActiveAsync` з `ActiveBookingLimit` (422 `ACTIVE_BOOKING_LIMIT`), `HasOverlapAsync` (409 `ROOM_UNAVAILABLE`). Далі зберігає `BookingDocument` зі статусом `Confirmed` і `Version = 1` та повертає 201. `LogRejected` логує відмови: за наявності `FieldErrors` — `ownerId` і кількість полів, інакше — текст помилки. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка | Новий файл. `ValidateStructure` перевіряє UUID `roomId`, наявність `attendeeCount`, `date`, `startTime`, `endTime` і формат дати/часу; помилки мають код `INVALID_REQUEST`. `ValidateBusiness` обрізає пробіли в назві й описі (порожній опис → `null`) та повертає коди `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`, `INVALID_TIME_RANGE` (крок і тривалість), `OUTSIDE_OFFICE_HOURS` (вихідні та години), `OUTSIDE_BOOKING_WINDOW` (мінімальний запас і горизонт). `SetError` залишає перший код і накопичує помилки полів; довжина рахується в Unicode runes. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг (options-клас) | Новий файл. Секція `Booking` зі значеннями за замовчуванням: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими ключами та значеннями, що й у `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` розбирає `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий у часовому поясі час (`IsInvalidTime`) і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тестових методів (6 `[Fact]`, 3 `[Theory]`; разом 15 випадків) для `BookingCreateValidation`: конвертація часу Варшави в UTC, некоректний `roomId`, обрізання назви й порожній опис, відсутня та задовга назва, перевищення місткості, некоректні інтервали, вихідний день, мінімальний запас часу. |

### Backend — збереження бронювань

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Поля власника, кімнати, назви, опису, кількості учасників, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`/`UpdatedAt` та скасування (`CancelledAt`, `CancelledBy`, `CancellationReason`). Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий файл. Колекція `bookings`; у конструкторі створюються індекси `ix_bookings_room_status_time` та `ix_bookings_owner_active`. Методи: `InsertAsync`; `CountActiveAsync` (бронювання власника зі статусом `Confirmed` і `EndAt > nowUtc`); `HasOverlapAsync` (пошук `Confirmed`-бронювання кімнати у якого `StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`). Коментар у коді зазначає, що перевірка й вставка виконуються без транзакції. |

### Backend — список активних кімнат

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`. `ListActiveAsync` повертає активні кімнати як `RoomResponse`; для порожнього кольору підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий файл. Колекція `rooms`, індекс `ix_rooms_active_capacity`; методи `FindByIdAsync` і `ListActiveAsync` (лише `IsActive`, сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Поля `Id`, `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий файл. Record `RoomResponse(Id, Name, Capacity, Color)`. |

### Backend — початкове наповнення кімнат

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. `ApplyAsync` одноразово для бази (маркер `rooms-mockup-v2` у `_seeds`) додає або оновлює за назвою кімнати: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. `DuplicateKey` під час запису маркера перехоплюється. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Маркер застосованого сіду: `Id`, `AppliedAt`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Під час відкриття скидає форму, завантажує кімнати й вибирає першу. Поля: кімната, назва (`maxLength={140}`), опис, учасники (початково 2), дата (сьогодні за офісним часом), початок 10:00 і кінець 11:00 (`step={900}`). `onSubmit` викликає `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері, для інших помилок — банер про мережеву помилку. Під час запиту поля, кнопки футера й закриття через `Modal` заблоковані, а кнопка має текст «Бронюю…». |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація форми) | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (до 100), опис (до 1000), цілу кількість учасників від 1 до місткості та заповненість дати й часу. `mapCreateApiErrors` переносить помилки `title`, `attendeeCount`, `roomId` до полів; для переліку кодів або за відсутності таких помилок повертає `banner` зі значенням `code`. Поля `date`, `startTime`, `endTime`, `description` не мапляться, що зазначено в коментарі. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий файл. Модальне вікно із заголовком, вмістом, необов'язковим `footer` і шириною `wide`; викликає `onClose` за Escape, натисканням на фон або кнопкою «×». |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено на порожній стан або список створених бронювань. Додано кнопку «＋ Нове бронювання», `CreateBookingModal` і toast «Бронювання створено ✓» на 3200 мс. Створені бронювання зберігаються лише у стані сторінки (`created`), нові — першими; картка показує назву, кімнату, інтервал, кількість учасників і мітку «Підтверджено». |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. Показує назву кімнати з кольоровим маркером. |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` повертає сьогоднішню дату в `OFFICE_TZ`; `toHHmm` обрізає час до `HH:mm`; `formatOfficeRange` форматує дату (`uk-UA`) та інтервал часу в `OFFICE_TZ`. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Реекспортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Додано виклики `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature`; після `builder.Build()` виконується `MockupRoomsSeed.ApplyAsync`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | утиліта (HTTP-запити) | Додано приклади запитів `GET /api/rooms` і `POST /api/bookings`. |
