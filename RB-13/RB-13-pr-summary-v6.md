# RB-13 — PR Summary

PR: https://github.com/neoversity-ak/room-booking/pull/7  
Бранча: feature/RB-13-create-room-booking → main  
Змінених файлів: 27

## Змінені файли:

### Backend — endpoint створення бронювання (`POST /api/bookings`)

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs` | API/контролер | Новий файл. `AddBookingFeature` прив'язує `BookingOptions` до секції конфігурації та реєструє `TimeProvider.System`, `BookingStore`, `CreateBookingService`. `MapBookingFeature` додає `POST /api/bookings` із `RequireAuthorization()` і метаданими відповідей 201/400/401/404/409/422. Хендлер `CreateAsync`: порожнє тіло → 400 `INVALID_REQUEST`; немає `ClaimTypes.NameIdentifier` → 401 `UNAUTHENTICATED`; помилка сервісу → JSON із його статус-кодом; успіх → 201 із `Location` `/api/bookings/{id}`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs` | модель/тип (DTO) | Новий клас запиту з nullable-полями `RoomId`, `Title`, `Description`, `AttendeeCount`, `Date`, `StartTime`, `EndTime`; атрибут `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля JSON. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs` | модель/тип (DTO) | Новий record відповіді з 16 полями бронювання, включно з `Status`, `Version` і полями скасування. Метод `From(BookingDocument)` мапить документ і позначає дати як UTC. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs` | сервіс/бізнес-логіка | Новий сервіс, метод `CreateAsync`. Послідовність: `ValidateStructure` (400) → пошук кімнати (404 `ROOM_NOT_FOUND`) → `IsActive` (422 `ROOM_INACTIVE`) → `ValidateBusiness` (422) → ліміт `ActiveBookingLimit` (422 `ACTIVE_BOOKING_LIMIT`) → `HasOverlapAsync` (409 `ROOM_UNAVAILABLE`) → запис документа зі `Status = Confirmed`, `Version = 1` і повернення 201. `LogRejected` логує відмови: за наявності `FieldErrors` — `ownerId` і кількість полів, інакше — лише текст помилки. |

### Backend — правила валідації бронювання

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs` | сервіс/бізнес-логіка (валідація) | Новий файл. `ValidateStructure` перевіряє UUID `roomId`, наявність `attendeeCount`, `date`, `startTime`, `endTime` і формат дати й часу (`INVALID_REQUEST`), формує `NormalizedCreateBooking`. `ValidateBusiness` перевіряє назву після trim (`TITLE_REQUIRED`, `TITLE_TOO_LONG`), опис (`DESCRIPTION_TOO_LONG`; порожній → `null`), учасників (`ATTENDEE_COUNT_OUT_OF_RANGE`, `CAPACITY_EXCEEDED`), крок і тривалість (`INVALID_TIME_RANGE`), вихідні та офісні години (`OUTSIDE_OFFICE_HOURS`), мінімальний час до початку й горизонт (`OUTSIDE_BOOKING_WINDOW`). Довжина рахується в Unicode runes. `fieldErrors` накопичує помилки полів, а `code` відповіді — код першої з них. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs` | конфіг (options-клас) | Новий клас для секції `Booking` зі значеннями за замовчуванням: `Europe/Warsaw`, 09:00–18:00, `MinLeadMinutes` 30, `HorizonDays` 30, тривалість 30–240 хв, `SlotStepMinutes` 15, `ActiveBookingLimit` 3, `TitleMaxLength` 100, `DescriptionMaxLength` 1000. |
| `backend/Neovercity.RoomBooking.Api/appsettings.json` | конфіг | Додано секцію `Booking` з тими самими 11 параметрами та значеннями, що й у `BookingOptions`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs` | утиліта | Новий статичний клас. `TryParseOfficeInstant` парсить `yyyy-MM-dd` і `HH:mm`, відхиляє неіснуючий локальний час (`IsInvalidTime`) і конвертує в UTC; `ToMinutes` переводить `HH:mm` у хвилини; `OfficeDateString` повертає офісну дату для UTC-моменту. |
| `backend/Neovercity.RoomBooking.Api.Tests/Features/Bookings/BookingCreateValidationTests.cs` | тест | Новий файл, 9 тестових методів: конвертація часу Warsaw → UTC, некоректний `roomId`, trim назви та `null` для порожнього опису, відсутня й задовга назва, перевищення місткості, некоректні інтервали й час поза офісними годинами, вихідний день, початок у межах 30 хв від поточного часу. |

### Backend — збереження бронювань, облік активних і перетинів

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs` | модель/тип (MongoDB document) | Новий документ бронювання: власник, кімната, назва, опис, кількість учасників, `StartAt`/`EndAt`, `TimeZone`, `Status`, `Version`, часові мітки та поля скасування `CancelledAt`, `CancelledBy`, `CancellationReason`. Додано константи `BookingStatuses`: `Confirmed`, `Cancelled`. |
| `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs` | доступ до даних | Новий store колекції `bookings`; у конструкторі створює індекси `ix_bookings_room_status_time` та `ix_bookings_owner_active`. Методи: `InsertAsync`; `CountActiveAsync` — кількість `Confirmed` бронювань власника з `EndAt > nowUtc`; `HasOverlapAsync` — пошук `Confirmed` бронювання кімнати, де `StartAt` раніше за `endAt`, а `EndAt` пізніше за `startAt`. Перевірка перетину і вставка виконуються без транзакції (зазначено в коментарі коду). |

### Backend — список активних кімнат (`GET /api/rooms`) і початкові дані

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs` | API/контролер | Новий файл. `AddRoomFeature` реєструє `RoomStore`; `MapRoomFeature` додає `GET /api/rooms` із `RequireAuthorization()`. Хендлер `ListActiveAsync` повертає активні кімнати як `RoomResponse`, для порожнього кольору підставляє `#6b7280`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomDocument.cs` | модель/тип (MongoDB document) | Новий документ кімнати: `Id`, `Name`, `Capacity`, `IsActive`, `Color` (за замовчуванням `#6b7280`). |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomResponse.cs` | модель/тип (DTO) | Новий record `RoomResponse(Id, Name, Capacity, Color)`. |
| `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs` | доступ до даних | Новий store колекції `rooms` з індексом `ix_rooms_active_capacity`. `FindByIdAsync` шукає кімнату за id незалежно від активності; `ListActiveAsync` повертає активні кімнати, відсортовані за `Name`. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs` | фікстура/сід | Новий сід `rooms-mockup-v2` із 5 кімнат: Рубін (4), Смарагд (8), Сапфір (12), Бурштин (2) — активні, Онікс (6) — неактивна. `ApplyAsync` пропускає роботу за наявності маркера в `_seeds`; наявні кімнати з такою самою назвою оновлює, відсутні вставляє з новим UUID, після чого записує маркер. |
| `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/SeedDocument.cs` | модель/тип (MongoDB document) | Новий документ маркера сіду: `Id`, `AppliedAt`. |

### Frontend — форма «Нове бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/features/bookings/CreateBookingModal.tsx` | компонент | Новий компонент. При відкритті скидає форму до початкових значень (2 учасники, сьогоднішня офісна дата, 10:00–11:00), завантажує кімнати через `listActiveRooms` і обирає першу. Поля: кімната, назва (`maxLength` 140), опис, учасники, дата, початок і кінець (`step` 900 с). `onSubmit` викликає `validateCreateForm`, потім `createBooking`; помилки API показує біля полів або в банері, інші помилки — як «Мережева помилка…». Під час запиту поля, кнопки й закриття заблоковані, текст кнопки — «Бронюю…»; кнопка відправлення також неактивна, коли список кімнат порожній. |
| `frontend/src/features/bookings/createValidation.ts` | утиліта (валідація) | Новий файл. `validateCreateForm` перевіряє вибір кімнати, назву (обов'язкова, до 100 символів), опис (до 1000), учасників (ціле число від 1 до місткості) та заповненість дати й часу. `mapCreateApiErrors` переносить до полів помилки `title`, `attendeeCount`, `roomId`; для кодів часу, вікна, перетину, ліміту, кімнати й `DESCRIPTION_TOO_LONG`, а також коли немає помилок цих полів, повертає код помилки як текст банера. |
| `frontend/src/features/bookings/api.ts` | API-клієнт | Новий файл. Типи `Room`, `CreateBookingPayload`, `Booking`; функції `listActiveRooms` (`GET /api/rooms`) і `createBooking` (`POST /api/bookings`). |
| `frontend/src/lib/ui/Modal.tsx` | компонент | Новий UI-компонент діалогу з `title`, `children`, `footer`, `wide`, `onClose`; закривається клавішею Escape, натисканням на фон і кнопкою «×»; має `role="dialog"` та `aria-modal`. |

### Frontend — сторінка «Мої бронювання»

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `frontend/src/pages/BookingsPage.tsx` | компонент (сторінка) | Заглушку «Розділ у розробці» видалено. Додано кнопку «＋ Нове бронювання», підключення `CreateBookingModal`, порожній стан і список карток (назва, кімната, час, учасники, позначка «Підтверджено»). `onCreated` закриває форму, додає бронювання на початок списку й показує toast «Бронювання створено ✓» на 3,2 с. Список зберігається лише у стані сторінки, без завантаження з API. |
| `frontend/src/features/bookings/officeFormat.ts` | утиліта | Новий файл. `officeToday` — поточна дата в `OFFICE_TZ`; `toHHmm` — обрізання часу до `HH:mm`; `formatOfficeRange` — підпис дати (`uk-UA`) та інтервалу часу для картки бронювання. |
| `frontend/src/features/bookings/RoomChip.tsx` | компонент | Новий компонент: назва кімнати з кольоровим маркером; використовується в картці бронювання та у формі. |
| `frontend/src/features/bookings/index.ts` | реекспорт | Новий файл: експортує `CreateBookingModal`, `formatOfficeRange`, `RoomChip` і типи `Booking`, `Room`. |

### Спільне

| Файл | Категорія | Що змінено |
| ---- | --------- | ---------- |
| `backend/Neovercity.RoomBooking.Api/Program.cs` | конфіг (точка входу) | Додано реєстрацію `AddRoomFeature` і `AddBookingFeature`, мапінг `MapRoomFeature` і `MapBookingFeature`, а також виклик `MockupRoomsSeed.ApplyAsync` під час старту застосунку, без умови за середовищем. |
| `backend/Neovercity.RoomBooking.Api/Neovercity.RoomBooking.Api.http` | docs (приклади HTTP-запитів) | Додано приклади запитів `GET /api/rooms` і `POST /api/bookings`. |
