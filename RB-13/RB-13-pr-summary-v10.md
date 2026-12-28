# `RB-13` — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — створення бронювання (`POST /api/bookings`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` прив'язує `BookingOptions` до секції `Booking` і реєструє `TimeProvider.System`, `BookingStore` (singleton), `CreateBookingService` (scoped). `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization()` і задекларованими статусами 201, 400, 401, 404, 409, 422. Порожнє тіло → 400 `INVALID_REQUEST` (`Request body is required.`); немає `ClaimTypes.NameIdentifier` → 401 `UNAUTHENTICATED`; успіх → 201 із `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий клас запиту з nullable-полями `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`. Атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий record відповіді з 16 полями бронювання, зокрема `OwnerId`, `Status`, `Version`, `CancelledAt`, `CancelledBy`, `CancellationReason`. Метод `From(BookingDocument)` позначає всі дати як `DateTimeKind.Utc`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий сервіс `CreateAsync`. Порядок: `ValidateStructure` (400) → пошук кімнати (404 `ROOM_NOT_FOUND`) → `IsActive` (422 `ROOM_INACTIVE`, поле `roomId`) → `ValidateBusiness` (422) → ліміт активних броней `activeCount >= ActiveBookingLimit` (422 `ACTIVE_BOOKING_LIMIT`, поле `date`) → перетин (409 `ROOM_UNAVAILABLE`, поле `startTime`) → вставка документа зі статусом `Confirmed`, `Version = 1`, однаковими `CreatedAt` і `UpdatedAt` (201). `LogRejected` пише відмови через `LogInformation`: за наявності `FieldErrors` — `ownerId` і кількість полів, інакше — лише `Message`; код помилки не логується. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure` повертає `INVALID_REQUEST`: `roomId` має бути GUID; `attendeeCount`, `date`, `startTime`, `endTime` обов'язкові; дата й час мають парситися. `ValidateBusiness` збирає помилки полів, а `code` відповіді бере від першої: `TITLE_REQUIRED`, `TITLE_TOO_LONG`, `DESCRIPTION_TOO_LONG`, `ATTENDEE_COUNT_OUT_OF_RANGE` (менше 1), `CAPACITY_EXCEEDED` (більше за місткість), `INVALID_TIME_RANGE` (не кратно кроку або тривалість поза межами), `OUTSIDE_OFFICE_HOURS` (субота, неділя або поза годинами офісу), `OUTSIDE_BOOKING_WINDOW` (`startAt` раніше ніж now + `MinLeadMinutes` або дата пізніше за `HorizonDays`). `title` і `description` проходять `Trim()`, порожній опис стає `null`, довжина рахується в Unicode rune. Додано клас `NormalizedCreateBooking`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг (клас опцій) | Новий клас для секції `Booking` зі значеннями за замовчуванням: `OfficeTimeZone` `Europe/Warsaw`, `OfficeOpen` `09:00`, `OfficeClose` `18:00`, `MinLeadMinutes` 30, `HorizonDays` 30, `DurationMinMinutes` 30, `DurationMaxMinutes` 240, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з 11 параметрами; значення збігаються зі значеннями за замовчуванням у `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` строго парсить `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і конвертує в UTC. `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тестових методів (6 `Fact`, 3 `Theory`). Перевіряють: конвертацію часу Варшави в UTC, некоректний `roomId`, trim назви й порожній опис → `null`, відсутню назву, назву зі 101 символу, 9 учасників при місткості 8, некоректні інтервали, вихідний день, старт у межах 30 хв від поточного часу. |

### Backend — збереження бронювань

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB-документ) | Новий документ бронювання: `Id` (GUID-рядок), власник, кімната, назва, опис, кількість учасників, `StartAt`, `EndAt`, `TimeZone` (`Europe/Warsaw`), `Status` (`Confirmed`), `Version` (1), дати створення й оновлення, поля скасування. Константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий store для колекції `bookings`. У конструкторі створює індекси `ix_bookings_room_status_time` і `ix_bookings_owner_active`. `InsertAsync` вставляє документ; `CountActiveAsync` рахує `Confirmed`-броні власника з `EndAt` пізніше за `nowUtc`; `HasOverlapAsync` шукає `Confirmed`-бронь тієї ж кімнати, у якої `StartAt` раніше за новий `endAt`, а `EndAt` пізніше за новий `startAt`. Коментар у коді зазначає, що перевірка й вставка виконуються без транзакції. |

### Backend — список активних кімнат (`GET /api/rooms`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization()` і задекларованими статусами 200, 401. Для кімнати з порожнім кольором повертає `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий record `RoomResponse(Id, Name, Capacity, Color)`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB-документ) | Новий документ кімнати: `Id` (GUID-рядок), `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий store для колекції `rooms`. У конструкторі створює індекс `ix_rooms_active_capacity`. `FindByIdAsync` шукає за `Id`; `ListActiveAsync` повертає кімнати з `IsActive`, відсортовані за `Name`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий seed `rooms-mockup-v2`: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні, Онікс (6) — неактивна. За наявності маркера в `_seeds` не виконується. Кімнату з такою ж назвою оновлює (місткість, активність, колір), інакше створює з новим GUID. Після застосування пише маркер і лог `Applied seed`; помилку `DuplicateKey` під час запису маркера ігнорує. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB-документ) | Новий документ-маркер seed: `Id`, `AppliedAt`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Нова модалка «Нове бронювання». При відкритті скидає форму, завантажує кімнати й вибирає першу; помилка завантаження — `Не вдалося завантажити кімнати`. Початкові значення: 2 учасники, сьогоднішня офісна дата, 10:00–11:00. Атрибути полів: назва `maxLength={140}`, учасники `min={1}`, час `step={900}`; опис без `maxLength`. Перед відправкою викликає `validateCreateForm`; порожній опис надсилає як `null`. «Забронювати» заблокована під час запиту або без кімнат (під час запиту — текст `Бронюю…`); під час запиту також заблоковані поля, «Скасувати» і закриття модалки. Помилки API показує біля полів або в банері; інші помилки — `Мережева помилка. Оновіть сторінку й спробуйте ще раз.` Під формою розташована підказка `підказку під формою «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней»` |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація форми) | Новий файл. `validateCreateForm`: кімната, назва, дата й час обов'язкові; назва до 100 символів, опис до 1000; учасників — ціле число від 1 до місткості кімнати. Крок часу, тривалість, години офісу й вікно бронювання на клієнті не перевіряє. `mapCreateApiErrors` переносить до полів лише помилки `title`, `attendeeCount`, `roomId`; для 8 перелічених кодів (зокрема `ROOM_UNAVAILABLE`, `ACTIVE_BOOKING_LIMIT`, `INVALID_TIME_RANGE`) або за відсутності помилок цих полів повертає в банер сам код помилки. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` повертає поточну дату `YYYY-MM-DD` в `OFFICE_TZ`; `toHHmm` обрізає час до `HH:mm`; `formatOfficeRange` форматує дату (`uk-UA`) й інтервал часу в `OFFICE_TZ`. |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий компонент: назва кімнати з кольоровою міткою. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Реекспортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip`, типи `Booking` і `Room`. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий UI-компонент діалогу (`role="dialog"`, `aria-modal`) із заголовком, вмістом і необов'язковим footer. Закривається через Escape, клік по фону або кнопку «×». Ширина 560px, із `wide` — 680px. |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено на екран зі списком створених бронювань: кнопка «＋ Нове бронювання» відкриває модалку, для порожнього списку є окремий текст. Після створення модалка закривається, бронь додається на початок списку з міткою «Підтверджено», на 3200 мс з'являється toast `Бронювання створено ✓`. Список зберігається лише у стані сторінки; запиту на отримання броней немає. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Підключено `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature`. Під час старту, до налаштування middleware, викликається `MockupRoomsSeed.ApplyAsync`. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади HTTP-запитів) | Додано приклади `GET /api/rooms` і `POST /api/bookings`. |
