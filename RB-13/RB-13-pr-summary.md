# `RB-13` — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — створення бронювання (Features/Bookings)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` прив'язує `BookingOptions` до секції `Booking` і реєструє `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()`; задекларовані відповіді: 201, 400, 401, 404, 409, 422. Хендлер `CreateAsync`: порожнє тіло → 400 `INVALID_REQUEST`; немає claim `NameIdentifier` → 401 `UNAUTHENTICATED`; помилка сервісу → її статус і JSON; успіх → 201 з `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно виконує: `ValidateStructure` (400) → пошук кімнати (`ROOM_NOT_FOUND`, 404) → перевірку `IsActive` (`ROOM_INACTIVE`, 422) → `ValidateBusiness` (422) → ліміт активних броней (`ACTIVE_BOOKING_LIMIT`, 422) → перетин інтервалів (`ROOM_UNAVAILABLE`, 409) → вставку документа зі статусом `Confirmed` і `Version = 1` (201). `LogRejected` логує відмови: для помилок із `FieldErrors` — `ownerId` і кількість полів, для решти — лише `Message`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure`: `roomId` як GUID, обов'язковість `attendeeCount`, `date`, `startTime`, `endTime`, конвертація офісного часу в UTC; помилки — `INVALID_REQUEST`. `ValidateBusiness`: trim назви й опису, порожній опис → `null`, довжина рахується в Unicode runes; коди `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`, `INVALID_TIME_RANGE` (крок і тривалість), `OUTSIDE_OFFICE_HOURS` (вихідні та години), `OUTSIDE_BOOKING_WINDOW` (мінімальний час до початку й горизонт). У відповіді `code` — перша знайдена помилка, `fieldErrors` — перше повідомлення для кожного поля. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | сервіс доступу до даних (MongoDB) | Новий файл. Колекція `bookings`; у конструкторі створюються індекси `ix_bookings_room_status_time` і `ix_bookings_owner_active`. Методи: `InsertAsync`; `CountActiveAsync` (броні власника у статусі `Confirmed` з `EndAt` пізніше за поточний час); `HasOverlapAsync` (`Confirmed`-броні кімнати, у яких `StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`). Коментар у коді зазначає, що перевірка та вставка виконуються без транзакції. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип | Новий файл. Документ броні: `Id` (GUID-рядок), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason`. Константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий файл. Record з тими самими полями, що й `BookingDocument`; `From(doc)` мапить документ і позначає дати як UTC. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг | Новий файл. Параметри секції `Booking` зі значеннями за замовчуванням: `OfficeTimeZone` `Europe/Warsaw`, `OfficeOpen` 09:00, `OfficeClose` 18:00, `MinLeadMinutes` 30, `HorizonDays` 30, `DurationMinMinutes` 30, `DurationMaxMinutes` 240, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тестових методів (15 випадків з `InlineData`) для `BookingCreateValidation`: конвертація Warsaw → UTC, некоректний `roomId`, trim назви та порожній опис, відсутня й задовга назва, перевищення місткості, некоректні інтервали, вихідний день, початок у межах 30 хв від поточного часу. |

### Backend — кімнати (Features/Rooms)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()`, що повертає активні кімнати; для порожнього кольору підставляється `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | сервіс доступу до даних (MongoDB) | Новий файл. Колекція `rooms`, індекс `ix_rooms_active_capacity`; методи `FindByIdAsync` і `ListActiveAsync` (лише `IsActive`, сортування за `Name`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип | Новий файл. Поля `Id`, `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий файл. Record `RoomResponse(Id, Name, Capacity, Color)`. |

### Backend — інфраструктура, сід і конфігурація

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` парсить `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. Сід `rooms-mockup-v2` застосовується один раз на базу за маркером у `_seeds`. Кімнати: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. Наявні кімнати шукаються за `Name` і отримують `Capacity`, `IsActive`, `Color` зі специфікації; нові вставляються з GUID. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип | Новий файл. Маркер застосованого сіда: `Id`, `AppliedAt`. |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Додано `AddRoomFeature()`, `AddBookingFeature(builder.Configuration)`, `MapRoomFeature()`, `MapBookingFeature()` і виклик `MockupRoomsSeed.ApplyAsync` під час старту застосунку; додано відповідні `using`. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з 11 параметрами; значення збігаються з дефолтами `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | файл HTTP-запитів для ручного виклику API | Додано приклади запитів `GET /api/rooms` і `POST /api/bookings` з тілом. |

### Frontend — форма створення бронювання (features/bookings)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Модалка «Нове бронювання» з полями кімнати, назви (`maxLength` 140), опису, кількості учасників, дати, початку й кінця (`step` 900 с). Під час відкриття скидає форму до початкових значень (2 учасники, сьогоднішня офісна дата, 10:00–11:00), завантажує кімнати й обирає першу. `onSubmit` запускає `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері, для інших помилок — текст про мережеву помилку. Під час запиту поля, кнопки футера та закриття модалки заблоковані. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація) | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (до 100 символів), опис (до 1000), кількість учасників (ціле від 1 до місткості), заповненість дати й часу. `mapCreateApiErrors` мапить на поля лише `title`, `attendeeCount`, `roomId`; для восьми перелічених кодів (зокрема `ROOM_UNAVAILABLE`, `ACTIVE_BOOKING_LIMIT`, `INVALID_TIME_RANGE`) або за відсутності змаплених полів повертає `banner` зі значенням `code`. Коментар у коді зазначає, що неповний мапінг навмисний. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` (дата в `OFFICE_TZ`), `toHHmm` (обрізання до `HH:mm`), `formatOfficeRange` (дата в локалі `uk-UA` та інтервал часу в офісній зоні). |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. `RoomChip` показує назву кімнати з кольоровим маркером. |
| `frontend/src/features/bookings/index.ts` | модуль реекспорту | Новий файл. Експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip`, типи `Booking` і `Room`. |

### Frontend — сторінка бронювань і спільний UI

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено на кнопку «＋ Нове бронювання», модалку створення, порожній стан і список створених броней (назва, `RoomChip`, час, кількість учасників, мітка «Підтверджено»). Створені броні зберігаються лише у стані сторінки `created`; коментар у коді пояснює це відсутністю `GET /api/bookings`. Після створення на 3,2 с з'являється тост «Бронювання створено ✓». |
| `frontend/src/lib/ui/Modal.tsx` | компонент (спільний UI) | Новий файл. `Modal` з пропсами `title`, `children`, `footer`, `wide`, `onClose`; закривається клавішею Escape, кліком по фону та кнопкою «×»; має `role="dialog"` і `aria-modal`. |
