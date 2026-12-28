# `RB-13` — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: `feature/RB-13-create-room-booking` → `main`  
Змінених файлів: 27

## Змінені файли:

### Backend — створення бронювання (`POST /api/bookings`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` реєструє `BookingOptions`, `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` з `RequireAuthorization` та OpenAPI-описом відповідей 201/400/401/404/409/422. `CreateAsync` повертає 400 `INVALID_REQUEST` для порожнього тіла, 401 `UNAUTHENTICATED` без `NameIdentifier`, помилку сервісу з його статусом або `201 Created` із `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий файл. `CreateAsync` послідовно виконує: `ValidateStructure` (400), пошук кімнати (404 `ROOM_NOT_FOUND`), перевірку `IsActive` (422 `ROOM_INACTIVE`), `ValidateBusiness` (422), ліміт активних броней (422 `ACTIVE_BOOKING_LIMIT`), перетин інтервалів (409 `ROOM_UNAVAILABLE`). Далі зберігає `BookingDocument` зі статусом `Confirmed` і `Version = 1`. `LogRejected` логує відхилені запити. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий файл. Nullable-поля `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; для невідомих JSON-полів задано `JsonUnmappedMemberHandling.Disallow`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий файл. Record відповіді з полями бронювання, зокрема `Status`, `Version` і полями скасування; `From` мапить `BookingDocument` і позначає дати як UTC. |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Додано `AddRoomFeature`, `AddBookingFeature`, `MapRoomFeature`, `MapBookingFeature` і виклик `MockupRoomsSeed.ApplyAsync` під час старту застосунку. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | утиліта (HTTP-запити для ручного виклику) | Додано приклади запитів `GET /api/rooms` і `POST /api/bookings` з JSON-тілом. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure` перевіряє GUID кімнати, наявність `attendeeCount`, `date`, `startTime`, `endTime` і формат дати/часу (`INVALID_REQUEST`), створює `NormalizedCreateBooking`. `ValidateBusiness` обрізає пробіли в назві й описі, порожній опис перетворює на `null` і перевіряє: назву (`TITLE_REQUIRED`, `TITLE_TOO_LONG`), опис (`DESCRIPTION_TOO_LONG`), учасників (`ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`), крок і тривалість (`INVALID_TIME_RANGE`), вихідні й офісні години (`OUTSIDE_OFFICE_HOURS`), мінімальний час до початку й горизонт (`OUTSIDE_BOOKING_WINDOW`). Код відповіді — перша знайдена помилка; `fieldErrors` накопичує помилки по полях. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий файл. `TryParseOfficeInstant` розбирає `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий у часовому поясі час і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг | Новий файл. Клас секції `Booking` із типовими значеннями: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими значеннями, що й типові в `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл. Тести `ValidateStructure` (конвертація Warsaw → UTC, некоректний `roomId`) і `ValidateBusiness` (нормалізація назви й опису, відсутня/задовга назва, перевищення місткості, некоректні інтервали, позаофісний час, вихідний день, початок раніше ніж за 30 хв). |

### Backend — збереження бронювань

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий файл. Колекція `bookings` з індексами `ix_bookings_room_status_time` та `ix_bookings_owner_active`. `InsertAsync` додає запис; `CountActiveAsync` рахує `Confirmed`-броні власника з `EndAt` у майбутньому; `HasOverlapAsync` шукає `Confirmed`-бронь кімнати з перетином інтервалу. Коментар у коді зазначає, що перевірка та вставка виконуються без транзакції. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Документ бронювання: власник, кімната, назва, опис, учасники, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, дати створення/оновлення та поля скасування. `BookingStatuses` містить `Confirmed` і `Cancelled`. |

### Backend — список активних кімнат (`GET /api/rooms`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` з `RequireAuthorization`. `ListActiveAsync` повертає активні кімнати; для порожнього кольору підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий файл. Колекція `rooms` з індексом `ix_rooms_active_capacity`; `FindByIdAsync` шукає кімнату за id, `ListActiveAsync` повертає активні, відсортовані за назвою. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Поля `Id`, `Name`, `Capacity`, `IsActive`, `Color` (типово `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий файл. Record `RoomResponse(Id, Name, Capacity, Color)`. |

### Backend — початкове наповнення кімнат

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий файл. `ApplyAsync` один раз на базу (маркер `rooms-mockup-v2` у `_seeds`) додає або за збігом назви оновлює кімнати: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні; Онікс (6) — неактивна. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB-документ) | Новий файл. Маркер застосованого сіду: `Id` і `AppliedAt`. |

### Frontend — форма створення бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий файл. Модальна форма «Нове бронювання» з полями кімнати, назви, опису, учасників, дати, початку й кінця. При відкритті скидає поля (сьогоднішня офісна дата, 10:00–11:00, 2 учасники), завантажує кімнати й вибирає першу. `onSubmit` запускає `validateCreateForm`, викликає `createBooking`, показує помилки полів або банер. Під час запиту поля, кнопки футера й закриття заблоковані. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація форми) | Новий файл. `validateCreateForm` перевіряє кімнату, назву (до 100 символів), опис (до 1000), учасників (від 1 до місткості), наявність дати й часу. `mapCreateApiErrors` переносить у поля помилки `title`, `attendeeCount`, `roomId`; для переліку кодів або за відсутності цих помилок повертає код API як текст банера. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` повертає поточну дату в `OFFICE_TZ`, `toHHmm` обрізає час до `HH:mm`, `formatOfficeRange` форматує дату й інтервал бронювання. |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий файл. `RoomChip` показує назву кімнати з кольоровим маркером. |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий файл. Діалог із заголовком, вмістом, необов'язковим футером і широким варіантом `wide`; викликає `onClose` за Escape, кліком на фон або кнопкою «×». |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл. Експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» замінено на кнопку «＋ Нове бронювання», порожній стан, список створених броней і `CreateBookingModal`. `onCreated` закриває форму, додає бронь на початок списку й показує тост «Бронювання створено ✓» на 3200 мс. Список зберігається лише у стані сторінки: `GET /api/bookings` у цьому PR немає. |
