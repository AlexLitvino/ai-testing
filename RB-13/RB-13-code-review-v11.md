# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2027-01-01`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API] · Додатково покриває: REQ-6.2.2 [API] · Додатково покриває: REQ-6.4.1 [API] · Додатково покриває: REQ-6.4.2 [API] · Додатково покриває: REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:18-25` + `frontend/src/features/auth/RequireAuth.tsx:5-23` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:42-44` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` + `frontend/src/features/bookings/CreateBookingModal.tsx:103-113` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-33` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:203-242` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:132-135` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:100-101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-228` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:45-62` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:67-80` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Program.cs:43` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:74` @ `80200fe` — ендпоінт зареєстровано й не виключено зі специфікації; специфікація доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `backend/Neovercity.RoomBooking.Api/Program.cs:42` + `frontend/src/features/bookings/api.ts:39-41` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:74` @ `80200fe` — форма викликає `GET /api/rooms`, ендпоінт зареєстровано; специфікація доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней» після зміни конфігу.
- **Фактично:** текст підказки жорстко заданий у розмітці: «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Конфіг на фронтенд не передається, тому години й тривалість не зміняться.
- **Примітка для runtime:** Напис кнопки в коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+» (`frontend/src/pages/BookingsPage.tsx:46`).

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe`
- **Очікувано:** після зміни параметра в конфігу запит одразу оцінюється за новим значенням (D1–D4).
- **Фактично:** конфіг читається через `IOptions`, значення якого кешується на весь час роботи процесу. Кроку перезапуску в TC немає, тому без нього діють старі значення, і D1, D2 та D3 отримають `201` замість `422`. D4 дасть очікуваний результат і зі старим конфігом: ліміт уже дорівнює 3. Самі правила беруть межі з конфігу (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-216` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-242` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-266` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54`), тож після перезапуску D1–D4 мають виконатися — підтвердити в runtime.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `201` для `ownerId` будь-якого типу (D1–D5).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Будь-який `ownerId` у тілі спричиняє помилку читання JSON і відповідь `400`; це стосується всіх наборів D1–D5, включно з `null`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` @ `80200fe`
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Будь-який `ownerId` у тілі спричиняє помилку читання JSON і відповідь `400`, тому бронювання і поля `ownerId` у відповіді немає. Сам власник береться із сесії, а не з тіла.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** `201`; `ownerId` документа дорівнює користувачу сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Будь-який `ownerId` у тілі спричиняє помилку читання JSON і відповідь `400`, до `InsertAsync` виконання не доходить, документ не створюється.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` @ `80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка перетину й вставка — окремі операції без транзакції, блокування чи унікального індексу (це зазначено і в коментарі `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46`). Обидва запити можуть пройти `HasOverlapAsync` до вставки й отримати `201`. Проявляється не щоразу, тому в runtime пару запитів варто повторити кілька разів.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`
- **Очікувано:** рівно один `Confirmed`-документ кімнати R на `12:00`–`13:00`.
- **Фактично:** перевірка перетину й вставка — окремі операції без транзакції, блокування чи унікального індексу (це зазначено і в коментарі `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46`). За одночасних запитів можуть з’явитися два `Confirmed`-документи на один слот. Проявляється не щоразу.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fe`
- **Очікувано:** один запит отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT` за 4 активних бронювань.
- **Фактично:** ліміт дорівнює 3 замість 5, тому за 4 активних бронювань обидва запити отримають `422`. Крім того, підрахунок і вставка не атомарні: навіть із лімітом 5 обидва одночасні запити можуть отримати `201`.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** рівно 5 активних confirmed-документів після двох одночасних запитів.
- **Фактично:** ліміт дорівнює 3 замість 5: обидва запити буде відхилено, лишиться 4 документи. Крім того, підрахунок і вставка не атомарні: із лімітом 5 могло б стати 6.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`. Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** D1 (4 активних) → `201`; D2 (5 активних) → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт дорівнює 3 замість 5, умова `activeCount >= 3` відхиляє вже четверте бронювання. D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 відповідає очікуванню; підтвердити в runtime.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`
- **Очікувано:** D1 (бронювання триває) → `422`; D2 (бронювання завершилося) → `201`.
- **Фактично:** завершені бронювання правильно виключає умова `EndAt > nowUtc`, але ліміт дорівнює 3 замість 5. У D2 лишаються 4 активні бронювання, тому відповідь — `422` замість `201`. D1 відповідає очікуванню; підтвердити в runtime.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`. Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** перша помилка за порядком перевірок; D1 → `400 INVALID_REQUEST`.
- **Фактично:** розбіжність у D1 (невідоме поле `foo`). `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`. Порядок перевірок для D2–D10 у коді відповідає очікуваному; підтвердити в runtime.
- **Примітка для runtime:** Кімнати R, Q, N з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам. Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`. Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`
- **Очікувано:** під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** рендериться «Рубін · місткість: 4 осіб»: спершу мітка з назвою кімнати, далі «· місткість: …» з малої літери. Значення місткості береться з вибраної кімнати.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** запит відхиляється під час читання JSON: невідоме поле `foo`. Але `code` гарантовано не завжди. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** запит відхиляється під час читання JSON: об’єкт у `title`. Але `code` гарантовано не завжди. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** запит відхиляється під час читання JSON: дробове `attendeeCount`. Але `code` гарантовано не завжди. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** запит відхиляється під час читання JSON: невідоме для контракту поле `id`. Але `code` гарантовано не завжди. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-35` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** запит відхиляється під час читання JSON: D1 (об’єкт у `title`) і D2 (невідомий ключ `$set`). Але `code` гарантовано не завжди. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений лише в `Development`. Поза `Development` помилка читання JSON не стає винятком, `JsonRequestExceptionHandler` не викликається, і відповідь — `400` з порожнім тілом, без `code`. Середовища TC не задає, тому розбіжність можлива (правило 11). У `Development` очікується `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** D1–D3 → не `2xx`.
- **Фактично:** розбіжність у D2: для Minimal API діють веб-налаштування `System.Text.Json`, де `NumberHandling` = `AllowReadingFromString`; `Program.cs` їх не змінює. Тому `"4"` читається як число 4 і запит отримує `201`. D1 (`123`) і D3 (масив) у рядковому полі спричиняють помилку читання JSON і `400`; підтвердити в runtime.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** D1–D3 → кількість документів = N.
- **Фактично:** розбіжність у D2: для Minimal API діють веб-налаштування `System.Text.Json`, де `NumberHandling` = `AllowReadingFromString`; `Program.cs` їх не змінює. Тому `"4"` читається як число 4, запит проходить валідацію, і документ створюється (N+1). D1 і D3 відхиляються до виклику сервісу; підтвердити в runtime.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** запис є, але без причини: для помилок із `fieldErrors` логується лише `booking create failed owner={OwnerId} fields={Fields}`, де `Fields` — кількість полів. `error.Code` у лог не потрапляє.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`
- **Очікувано:** підказка закінчується на «до 5 активних броней».
- **Фактично:** у розмітці жорстко задано «до 3 активних броней»; решта тексту збігається з очікуваним.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній або не-UUID `roomId` дає помилку структури й `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → не `2xx`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки `roomId` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1 і D2 → кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` — `description` nullable, відсутнє значення трактується як `null` без помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без `description` → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `attendeeCount` дає помилку структури й `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без `attendeeCount` → не `2xx`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за відсутнього `attendeeCount` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `date` дає помилку структури й `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без `date` → не `2xx`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за відсутнього `date` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `startTime` дає помилку структури й `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без `startTime` → не `2xx`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за відсутнього `startTime` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `endTime` дає помилку структури й `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без `endTime` → не `2xx`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за відсутнього `endTime` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Results.Created` формує `Location` з того самого `Id`, що й тіло; `BookingResponse` має всі 16 полів і не має `_id`; поля скасування — `null`; відповідь будується з об’єкта, який вставляється в БД.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `Location` = `/api/bookings/{id}`; `id` є (REQ-6.2.1), `_id` немає (REQ-6.2.2); усі поля присутні (REQ-6.4.1); поля скасування = `null` (REQ-6.4.2); значення відповіді й документа збігаються (REQ-6.6).
- **Ризик поза умовами TC:** `createdAt`/`updatedAt` у відповіді беруться з об’єкта в пам’яті з точністю 100 нс (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95`), а BSON Date зберігає мілісекунди. За зафіксованого `08:00:00.000` значення збігаються. Якщо серверний годинник іде, відповідь матиме дробові знаки після мілісекунд, яких немає в документі (REQ-6.6).
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — офісний час конвертується в UTC; `DateTimeKind.Utc` серіалізується із суфіксом `Z`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` — відповідь будується лише з новоствореного документа, дані інших бронювань до неї не потрапляють.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` і `ownerId` бронювання X.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` — ендпоінт вимагає авторизації, cookie-обробник повертає `401` замість перенаправлення.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без сесії → `401`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:18-25` + `frontend/src/features/auth/RequireAuth.tsx:5-23` @ `80200fe` — `/bookings` загорнуто в `RequireAuth`; без користувача виконується `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:42-44` @ `80200fe` — `ownerId` береться з `ClaimTypes.NameIdentifier` сесії; ролі не перевіряються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `ownerId` = ідентифікатор користувача A.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — `GET /api/rooms` повертає лише кімнати з `IsActive`, форма показує всі отримані.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** D1: «Сапфір» є в списку; D2: «Опал» відсутня.
- **Примітка для runtime:** Кімнати R, N з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` + `frontend/src/features/bookings/CreateBookingModal.tsx:103-113` @ `80200fe` — сервер під час збереження заново читає кімнату й перевіряє `IsActive`; форма кімнату повторно не перевіряє.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** після деактивації → `422 ROOM_INACTIVE`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` — якщо кімнату не знайдено, повертається `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `404`, `code` = `"ROOM_NOT_FOUND"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — для неактивної кімнати повертається `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ROOM_INACTIVE"`.
- **Примітка для runtime:** Кімнату N з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` — застосовується лише `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома пробілами.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується значення після `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — помилка виникає лише за довжини понад 100.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 (100) → `201`; D2 (101) → `422 TITLE_TOO_LONG`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` — `null`/відсутній і порожній після `Trim()` `title` дають `TITLE_REQUIRED`; перевірка структури `title` не чіпає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-33` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — порожня після `trim()` назва дає помилку на клієнті, запит не надсилається; сервер має таку саму перевірку.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1 і D2 → кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — довжина рахується після `Trim()`, помилка — лише понад 1000.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` — порожній, пробільний і `null` опис нормалізується до `null`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1–D3 → `201`, `description` документа = `null`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис проходить лише `Trim()`, розмітка не обробляється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `201`, `description` без змін після розбору JSON.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується рядок без обробки розмітки.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1 і D2 → `description` документа без змін.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — `attendeeCount < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ATTENDEE_COUNT_OUT_OF_RANGE"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` — значення понад місткість → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"CAPACITY_EXCEEDED"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` — форма порівнює з місткістю, завантаженою під час відкриття (6 ≤ 8), а сервер заново читає кімнату й порівнює з 4.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"CAPACITY_EXCEEDED"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — 1 і 8 не потрапляють під жодну умову помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` — обидва часи прив’язані до однієї дати; від’ємна тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — конвертація враховує літній час `Europe/Warsaw` (UTC+2).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується час, конвертований в UTC з урахуванням літнього часу.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — дата й час парсяться строго за `yyyy-MM-dd` і `HH:mm`; помилка дає `400 INVALID_REQUEST` із сервісу, незалежно від середовища.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` — форма надсилає дату й час рядками без перетворення; пояс офісу застосовує сервер.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z` за поясу `America/New_York`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Напис кнопки в коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+» (`frontend/src/pages/BookingsPage.tsx:46`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` — час, не кратний 15 хв, дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — помилка — лише за тривалості менше 30 або понад 240 хв.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 (30) і D3 (240) → `201`; D2 (15) і D4 (255) → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — `startMin < open` хибне для 09:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `09:00`–`10:00` → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — `endMin > close` хибне для 18:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `17:00`–`18:00` → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — `startMin >= close` істинне для 18:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"OUTSIDE_OFFICE_HOURS"`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя та вихід за 09:00–18:00 дають `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` — помилка — лише коли `startAt` раніше за поточний час + 30 хв; рівно 30 хв дозволено.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** порівняння враховує частки секунди (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-259`). За зафіксованого `08:00:00.000` набір D1 проходить. Якщо годинник іде, уже за `08:00:00.001` запит D1 отримає `422 OUTSIDE_BOOKING_WINDOW`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` — остання дозволена дата — офісна дата моменту «зараз + 30 діб»; порівняння включне.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`; D3 → `201`.
- **Ризик поза умовами TC:** 30 днів додаються до часу в UTC, а не до офісної дати (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265`). Якщо в межах горизонту переводять годинник, близько опівночі межа зсувається на день. Приклад: за серверного часу `2030-09-30T22:30:00Z` (офісна дата 2030-10-01) остання дозволена дата — 2030-10-30, і 30-й день 2030-10-31 отримає `422`. Дати наборів D1–D3 переведення годинника не охоплюють.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно рахується за серверним `TimeProvider`; форма вікна не перевіряє і надсилає запит.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"OUTSIDE_BOOKING_WINDOW"` попри годинник пристрою.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Напис кнопки в коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+» (`frontend/src/pages/BookingsPage.tsx:46`). Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки вікна метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Напис кнопки в коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+» (`frontend/src/pages/BookingsPage.tsx:46`). Серверний час застосунок бере з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`); налаштування для його зміни в коді немає, тому час треба задавати на рівні середовища або підміною `TimeProvider`.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64` @ `80200fe` — перетин шукається за строгими нерівностями, суміжні інтервали не збігаються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64` @ `80200fe` — перетин шукається лише за тим самим `RoomId`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — перетин із `Confirmed`-бронюванням кімнати дає `409` незалежно від власника.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` — активні бронювання рахуються лише за `OwnerId` користувача сесії.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** користувач A → `201`.
- **Примітка для runtime:** Кімнати R, Q з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Чинний ліміт — 3 (`backend/Neovercity.RoomBooking.Api/appsettings.json:25`), тому більшу кількість активних бронювань через застосунок не створити; додай їх напряму в `bookings`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` — `Id` — серверний `Guid.NewGuid()`; власник із сесії; `Europe/Warsaw`, `Confirmed`, версія 1; одна мітка часу для створення й оновлення; дати мають тип `DateTime`; вставка одна.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість = N+1 (REQ-19.12); `id` — UUID із відповіді; `ownerId` = A (REQ-19.2.1); `timeZone` (REQ-19.5.1); `status` (REQ-19.6.1); `version` (REQ-19.7.1); `createdAt` = `updatedAt` (REQ-19.8.1); `cancelledAt` = `null` (REQ-19.9.1); чотири дати — BSON Date (REQ-19.10.1).
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — обидві відмови завершують метод до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:203-242` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` — клієнтська валідація записує помилку відповідного поля, `FieldError` виводить її під цим полем.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць.

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` — авторизація виконується в middleware до читання тіла запиту.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без сесії з полем `foo` → `401`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — тіло `409` складається лише зі сталих текстів, даних знайденого бронювання в ньому немає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — помилка повертається як `ApiErrorResponse` з `code`, `message`, `fieldErrors`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`; `code` = `"TITLE_REQUIRED"`, є `message` і `fieldErrors`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:132-135` @ `80200fe` — клік установлює `formOpen`, і рендериться модалка «Нове бронювання».
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** натискання кнопки відкриває форму.
- **Примітка для runtime:** Напис кнопки в коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+» (`frontend/src/pages/BookingsPage.tsx:46`).

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` @ `80200fe` — після успіху `onCreated` закриває форму й показує повідомлення «Бронювання створено ✓».
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** форма закрита; підтвердження показано (REQ-22.2.1).
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Підтвердження зникає через 3200 мс (`frontend/src/pages/BookingsPage.tsx:27`), тож перевіряй одразу після відповіді.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` — після `201` бронювання додається на початок списку в стані сторінки, без перезавантаження.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** нове бронювання видно в «Мої бронювання» без перезавантаження.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Передумова «`RB-16` імплементована» в цій ревізії не виконана: запиту списку бронювань немає (`frontend/src/pages/BookingsPage.tsx:33`), список живе лише в стані сторінки. Повторити перевірку на збірці з `RB-16`.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` — у гілці помилки `setFields` не викликається, форма лишається відкритою.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Бронювання X із заданим `id` додай напряму в `bookings`: застосунок генерує `id` сам.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:100-101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` — `pending` установлюється перед запитом і знімається в `finally`; кнопка має `disabled={pending || …}`.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`); seed уже має свою «Сапфір» місткістю 12, тож у списку форми вибирай ту, що на 8 місць. Під час запиту напис кнопки змінюється на «Бронюю…» (`frontend/src/features/bookings/CreateBookingModal.tsx:148`), тому за текстом «Забронювати» її не знайти.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — невідоме поле `foo` спричиняє помилку читання JSON; сервіс і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — об’єкт у `title` спричиняє помилку читання JSON; сервіс і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — дробове `attendeeCount` спричиняє помилку читання JSON; сервіс і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — невідоме для контракту поле `id` спричиняє помилку читання JSON; сервіс і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — об’єкт у `title` (D1) і невідомий ключ `$set` (D2) спричиняє помилку читання JSON; сервіс і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів = N для D1 і D2.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — текст проходить лише `Trim()` і повертається як рядок.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D3 → `201`, значення поля без змін після розбору JSON.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` @ `80200fe` — значення записується рядковим полем типізованого документа, у запит до БД як оператор не потрапляє.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** D1–D3 → значення в документі без змін.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` — назва обрізається, час конвертується в UTC.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB (або його відсутність) проявляється лише при виконанні.
- **Перевірити в runtime:** `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`). Мапінгу імен у класах документів немає, тому поля в `bookings` зберігаються як `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, а `id` — як `_id` (рядок).

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` — дані прикладу проходять усі перевірки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло формуються під час виконання HTTP-запиту та залежать від стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`.
- **Примітка для runtime:** Кімнату R з `id` із передумови додай напряму в `rooms` (поля `_id`, `Name`, `Capacity`, `IsActive`, `Color`): створення кімнат у застосунку немає, а seed генерує випадкові `id` (`backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:52`).

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — опція рендериться як «{назва} · {місткість} місць».
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** для кімнати «Рубін» місткістю 4 показано «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — «Скасувати» задано сталим текстом; «Забронювати» показується, коли запит не виконується.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** у відкритій формі видно обидві кнопки.

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:45-62` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:67-80` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — операція має summary, тип запиту й відповіді, вимогу cookie-автентифікації та коди `400`, `401`, `404`, `409`, `422` зі схемою `ApiErrorResponse`. Scalar підключено лише в середовищі `Development`.
- **Чому статичного аналізу недостатньо:** рендер і реакцію інтерфейсу в браузері читанням коду не підтвердити.
- **Перевірити в runtime:** у Scalar (`Development`) для `POST /api/bookings` показано всі перелічені елементи.

## Підсумки тестування коду:

### Підсумок проходження

| Статус | Тест-кейси (TC-REQ) | Структурні (REQ) | Усього |
| --- | ---: | ---: | ---: |
| PASS | 0 | 5 | 5 |
| FAIL | 21 | 1 | 22 |
| RUNTIME | 74 | 3 | 77 |
| N/A | 0 | 0 | 0 |
| Blocker | 0 | 0 | 0 |
| Усього | 95 | 9 | 104 |

### Скільки йде в рантайм за поверхнею:

Cross-surface пункт рахується за кожною поверхнею окремо, тому «Усього» може перевищувати кількість пунктів.

| Поверхня | Кількість |
| --- | ---: |
| [UI] | 14 |
| [API] | 59 |
| [DB] | 25 |
| [Payment] | 0 |
| [Logs] | 1 |
| Усього | 99 |
