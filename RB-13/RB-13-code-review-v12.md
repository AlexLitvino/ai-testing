# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 (feature/RB-13-create-room-booking → main) / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2027-01-01`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe` |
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
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API] · Додатково покриває: REQ-6.2.2 [API] · Додатково покриває: REQ-6.4.1 [API] · Додатково покриває: REQ-6.4.2 [API] · Додатково покриває: REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-22` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` + `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:43` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:229` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:290` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:44-48` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:133-134` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:43-75` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:18` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` — лейбл «Назва зустрічі *» і placeholder задані літералами |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fe` — лейбл «Опис» і placeholder «Необов’язково» задані літералами |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` — чотири лейбли задані літералами |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-54` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:61-72` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:61-68` @ `80200fe` — ендпоінт зареєстровано й не виключено зі специфікації; вона доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:61-68` @ `80200fe` — `GET /api/rooms` зареєстровано й не виключено зі специфікації; вона доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`.
- **Очікувано:** крок 2 — підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки жорстко заданий у JSX: «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не отримує значень конфігу, тож після зміни годин і тривалості підказка лишається старою; збігається тільки ліміт 3.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe`.
- **Очікувано:** крок 2 — після зміни конфігу сервер одразу застосовує нове значення: D1 `422 OUTSIDE_OFFICE_HOURS`, D2 `422 INVALID_TIME_RANGE`, D3 `422 OUTSIDE_BOOKING_WINDOW`, D4 `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** самі правила беруть значення з конфігу, але `IOptions` читає секцію `Booking` один раз і кешує значення на весь час життя процесу. Перезапуску в кроках TC немає, тому без нього D1–D3 пройдуть зі старими 09:00–18:00, 240 хв і 30 днями та повернуть `201`. D4 дасть очікуваний код і без перезапуску, бо чинний ліміт уже 3.
- **Ризик поза умовами TC:** Межа горизонту рахується як UTC-час + 30×24 год (`BookingCreateValidation.cs:265`), а не календарними днями офісу. Якщо між «сьогодні» й 30-м днем переводять годинник, біля опівночі межа зсувається на день: наприклад, за серверного часу `2030-10-09T22:30:00Z` (00:30 10 жовтня в офісі) 30-й день `2030-11-09` уже поза межею `2030-11-08`; навесні за `2030-03-10T22:30:00Z` дозволено 31-й день. Помітити: `OUTSIDE_BOOKING_WINDOW` для 30-го дня або його відсутність для 31-го.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Після зміни секції `Booking` перезапустити застосунок — тоді очікування наборів D1–D4 відповідають коду. Ключі: `OfficeOpen`, `OfficeClose`, `DurationMaxMinutes`, `HorizonDays`, `ActiveBookingLimit`.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-22` @ `80200fe`.
- **Очікувано:** D1–D5 — `ownerId` у тілі ігнорується, код `201`.
- **Фактично:** у `CreateBookingRequest` немає властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Десеріалізація завершується помилкою, запит отримує `400` для всіх наборів D1–D5, незалежно від типу значення.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` @ `80200fe`.
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A).
- **Фактично:** у `CreateBookingRequest` немає властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Десеріалізація завершується помилкою, запит отримує `400`; бронювання не створюється, тож `ownerId` у відповіді немає.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe`.
- **Очікувано:** крок 1 — `201`; крок 2 — `ownerId` документа дорівнює користувачу сесії (A).
- **Фактично:** у `CreateBookingRequest` немає властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow`). Десеріалізація завершується помилкою, запит отримує `400`; документ не створюється, крок 2 виконати неможливо.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального індексу (коментар `BookingStore.cs:46` це підтверджує; індекс `ix_bookings_room_status_time` не унікальний). Два паралельні запити можуть обидва не побачити перетину й обидва отримати `201`. Проявляється не щоразу.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Гонку повторити кілька разів: один успішний прогін її відсутності не доводить.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ на цей інтервал.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального індексу (коментар `BookingStore.cs:46` це підтверджує; індекс `ix_bookings_room_status_time` не унікальний). Два паралельні запити можуть обидва не побачити перетину й обидва записати документ. Проявляється не щоразу.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`). Гонку повторити кілька разів: один успішний прогін її відсутності не доводить.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** рівно один запит отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт у коді — 3, а не 5 (`appsettings.json:25`, `BookingOptions.cs:23`), тому за 4 активних бронювань обидва запити отримають `422 ACTIVE_BOOKING_LIMIT`. Крім того, підрахунок і вставка не атомарні: за ліміту 5 обидва паралельні запити можуть побачити 4 і отримати `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`). Гонку видно лише з лімітом 5 у конфігу (потрібен перезапуск) і за кількох повторів.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** після двох одночасних запитів рівно 5 активних confirmed-бронювань.
- **Фактично:** чинний ліміт у коді — 3, а не 5 (`appsettings.json:25`, `BookingOptions.cs:23`), тому обидва запити відхиляються і лишається 4 документи. Крім того, за ліміту 5 неатомарні підрахунок і вставка можуть дати 6.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`). Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`). Гонку видно лише з лімітом 5 у конфігу (потрібен перезапуск) і за кількох повторів.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`.
- **Очікувано:** D1 (4 активні) → `201`; D2 (5 активних) → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт у коді — 3, а не 5 (`appsettings.json:25`, `BookingOptions.cs:23`). D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 відповідає очікуванню.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`).

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe`.
- **Очікувано:** D1 (бронювання триває) → `422 ACTIVE_BOOKING_LIMIT`; D2 (завершилося) → `201`.
- **Фактично:** умова `EndAt > now` правильно виключає завершене бронювання, але чинний ліміт у коді — 3, а не 5 (`appsettings.json:25`, `BookingOptions.cs:23`): у D2 лишаються 4 активні, і запит отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D1 відповідає очікуванню.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`). Сесія діє 8 год (`AuthFeatureExtensions.cs:33`), а час зсувається більш ніж на добу — після зміни часу увійти повторно, інакше буде `401`.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:290` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` @ `80200fe`.
- **Очікувано:** D1 → `400 INVALID_REQUEST`; D2 → `404 ROOM_NOT_FOUND`; D3 → `422 ROOM_INACTIVE`; D4–D10 → перша помилка за порядком REQ-20.2.
- **Фактично:** проблемний набір — D1 (`foo`). Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`. Порядок перевірок у D2–D10 відповідає очікуванням; їхні відповіді підтвердити в runtime.
- **Ризик поза умовами TC:** Межа горизонту рахується як UTC-час + 30×24 год (`BookingCreateValidation.cs:265`), а не календарними днями офісу. Якщо між «сьогодні» й 30-м днем переводять годинник, біля опівночі межа зсувається на день: наприклад, за серверного часу `2030-10-09T22:30:00Z` (00:30 10 жовтня в офісі) 30-й день `2030-11-09` уже поза межею `2030-11-08`; навесні за `2030-03-10T22:30:00Z` дозволено 31-й день. Помітити: `OUTSIDE_BOOKING_WINDOW` для 30-го дня або його відсутність для 31-го. Стосується набору D9.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`). Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`.
- **Очікувано:** під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем виводиться мітка кімнати й текст «· місткість: 4 осіб», тобто рядок «Рубін · місткість: 4 осіб» — з назвою кімнати, роздільником і малою літерою.
- **Примітка для runtime:** Окремо кімнату з місткістю 4 готувати не потрібно: «Рубін» (4, активна) створює seed (`MockupRoomsSeed.cs:18`), але з іншим `id`.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** невідоме поле відхиляється десеріалізацією, код `400` очікуваний. Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`.
- **Примітка для runtime:** Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** об’єкт не перетворюється на рядок, десеріалізація завершується помилкою, код `400` очікуваний. Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`.
- **Примітка для runtime:** Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** дробове число не перетворюється на `int`, десеріалізація завершується помилкою, код `400` очікуваний. Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`.
- **Примітка для runtime:** Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** `id` немає в контракті, невідоме поле відхиляється десеріалізацією, код `400` очікуваний. Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`.
- **Примітка для runtime:** Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fe`.
- **Очікувано:** D1, D2 — `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** об’єкт у `title` і невідомий ключ `$set` відхиляються десеріалізацією, код `400` очікуваний. Тіло `{code: "INVALID_REQUEST"}` формує лише `JsonRequestExceptionHandler`, а він спрацьовує, коли Minimal API кидає виняток. Це залежить від `RouteHandlerOptions.ThrowOnBadRequest`, який за замовчуванням увімкнено тільки в `Development`; у `Program.cs` його не задано. TC середовища не визначає: поза `Development` відповідь буде `400` з порожнім тілом, без `code`.
- **Примітка для runtime:** Зафіксувати значення `ASPNETCORE_ENVIRONMENT`; перевірити щонайменше в середовищі, відмінному від `Development`.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe`.
- **Очікувано:** D1–D3 → код не `2xx`.
- **Фактично:** HTTP JSON-параметри Minimal API базуються на `JsonSerializerDefaults.Web`, де дозволено читати числа з рядків (`AllowReadingFromString`); `Program.cs` це не змінює. Тому в D2 `"4"` перетворюється на 4, запит проходить і повертає `201`. D1 (`123`) і D3 (масив) у рядковому `title` відхиляються з `400`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** D1–D3 → кількість документів = N.
- **Фактично:** HTTP JSON-параметри Minimal API базуються на `JsonSerializerDefaults.Web`, де дозволено читати числа з рядків (`AllowReadingFromString`); `Program.cs` це не змінює. Тому в D2 `"4"` перетворюється на 4, запит проходить і документ записується: N+1. Для D1 і D3 запис не відбувається.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` @ `80200fe`.
- **Очікувано:** крок 2 — є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилки з `FieldErrors` пишеться лише `booking create failed owner=… fields=1`: власник і кількість полів. Ні `TITLE_REQUIRED`, ні іншої причини в записі немає. Відповідь `422 TITLE_REQUIRED` (крок 1) відповідає очікуванню.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`.
- **Очікувано:** підказка закінчується «… · до 5 активних броней».
- **Фактично:** текст жорстко заданий і закінчується «до 3 активних броней»; чинний ліміт у конфігу теж 3. Решта тексту підказки збігається.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній або не-GUID `roomId` дає `400 INVALID_REQUEST` ще до звернення до БД.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (без `roomId`) і D2 (`"not-a-uuid"`) → код не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — метод завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` — `Description` необов’язкове: відсутній ключ дає `null` і не створює помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `description` → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `attendeeCount` дає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `attendeeCount` → код не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — метод завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `attendeeCount` кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `date` дає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `date` → код не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — метод завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `date` кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `startTime` дає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `startTime` → код не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — метод завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `startTime` кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `endTime` дає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `endTime` → код не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — метод завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `endTime` кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` — `Location` формується з `booking.Id`; відповідь містить усі 16 полів із REQ-6.4.1, поля `_id` немає, поля скасування — `null`; відповідь і документ будуються з одного об’єкта.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** код `201`; `Location` = `/api/bookings/{id}`; `id` є (REQ-6.2.1), `_id` немає (REQ-6.2.2); усі поля присутні (REQ-6.4.1); поля скасування = `null` (REQ-6.4.2); значення збігаються з документом (REQ-6.6).
- **Ризик поза умовами TC:** `createdAt`/`updatedAt` у відповіді беруться з пам’яті з точністю .NET до 100 нс (`CreateBookingService.cs:45`, `:95`), а BSON Date зберігає мілісекунди. За заданого часу `08:00:00.000` значення рівні; якщо серверний час іде й має частки мілісекунди, REQ-6.6 не виконається. Помітити: у відповіді більше трьох знаків після секунди, у документі — три.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — офісний час переводиться в UTC, у відповіді дати мають `DateTimeKind.Utc`, тож серіалізуються із `Z`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` — відповідь `201` будується лише з нового документа; чуже бронювання до неї не потрапляє.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` і `ownerId` бронювання X.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — ендпоінт вимагає авторизації; подія cookie-автентифікації повертає `401 UNAUTHENTICATED` замість редиректу.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без cookie → `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — маршрут `/bookings` загорнуто в `RequireAuth`; без користувача виконується `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** редирект залежить від відповіді про сесію та роутингу в браузері.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії веде на `/sign-in`.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — `RequireAuthorization()` не вимагає ролі; `OwnerId` береться з claim `NameIdentifier` сесії.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `ownerId` = ідентифікатор користувача A.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — API повертає лише кімнати з `IsActive`; форма показує весь отриманий список.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 — «Сапфір» є у списку; D2 — «Опал» відсутня.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` + `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` @ `80200fe` — під час `POST` сервер заново читає кімнату; форма не перевіряє активність повторно і надсилає запит.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** після деактивації R відповідь `422`, `code` = `ROOM_INACTIVE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` — відсутня кімната дає `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — `IsActive = false` дає `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` — застосовується лише `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується рядок після `Trim()`, внутрішні пробіли збережено.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — `TITLE_TOO_LONG` лише за довжини понад 100.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (100 символів) → `201`; D2 (101) → `422 TITLE_TOO_LONG`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` @ `80200fe` — `null`, відсутній, порожній і пробільний `title` ведуть до `TITLE_REQUIRED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — порожня або пробільна назва дає локальну помилку, `createBooking` не викликається.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів лишається N.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — довжина рахується після `Trim()`, помилка лише понад 1000.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 (1004 до обрізання) → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` — порожній, пробільний і `null` опис нормалізується в `null`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1–D3 → `201`, `description` документа = `null`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис лише обрізається; HTML і Markdown не обробляються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1, D2 → `201`, `description` у відповіді без змін.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується рядок без перетворень розмітки.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1, D2 → `description` документа без змін.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — значення менше 1 дає `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `attendeeCount` = 0 → `422 ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` @ `80200fe` — порівняння з місткістю знайденої кімнати.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `attendeeCount` = 9 за місткості 8 → `422 CAPACITY_EXCEEDED`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:43` @ `80200fe` — форма порівнює з місткістю, завантаженою під час відкриття (8), і пропускає 6; сервер заново читає кімнату з місткістю 4.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** після зменшення місткості до 4 → `422 CAPACITY_EXCEEDED`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — значення 1 і 8 за місткості 8 помилок не дають.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (1) і D2 (8) → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — тривалість від’ємна, перенесення на наступну дату немає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `11:00`–`10:00` → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — переведення `Europe/Warsaw` → UTC враховує літній час (+2 год).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ пишуться UTC-моменти з урахуванням літнього часу.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` — строгий розбір `yyyy-MM-dd` і `HH:mm`; усі набори його не проходять і дають `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` — форма надсилає дату й час рядками без перерахунку; у UTC їх переводить сервер.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** за поясу `America/New_York` у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` — початок і кінець перевіряються на кратність 15 хв.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `10:00`–`10:00` → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — межі 30 і 240 хв включені.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (30 хв) і D3 (240 хв) → `201`; D2 (15 хв) і D4 (255 хв) → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — початок о 09:00 не менший за час відкриття.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `09:00`–`10:00` → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — кінець о 18:00 не більший за час закриття.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `17:00`–`18:00` → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` — початок о 18:00 дає `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `18:00`–`18:30` → `422 OUTSIDE_OFFICE_HOURS`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя відхиляються; у будні перевіряються межі 09:00–18:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` — відмова лише коли `startAt` раніше за «зараз + 30 хв»; рівність дозволена.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (рівно 30 хв) → `201`; D2 (на 1 с менше) → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** порівняння враховує частки секунди (`BookingCreateValidation.cs:258-259`). За зафіксованого `08:00:00.000` D1 проходить; якщо час іде, уже за `08:00:00.001` D1 отримає `422 OUTSIDE_BOOKING_WINDOW`. Помітити: нестабільний результат D1, коли час лише зсунуто, а не зупинено.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` — межа — офісна дата моменту «зараз + 30 діб», включно.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (`2030-12-05`) і D3 (`2030-12-06` за офісної дати 6 листопада) → `201`; D2 (`2030-12-06`) → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** Межа горизонту рахується як UTC-час + 30×24 год (`BookingCreateValidation.cs:265`), а не календарними днями офісу. Якщо між «сьогодні» й 30-м днем переводять годинник, біля опівночі межа зсувається на день: наприклад, за серверного часу `2030-10-09T22:30:00Z` (00:30 10 жовтня в офісі) 30-й день `2030-11-09` уже поза межею `2030-11-08`; навесні за `2030-03-10T22:30:00Z` дозволено 31-й день. Помітити: `OUTSIDE_BOOKING_WINDOW` для 30-го дня або його відсутність для 31-го.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно рахується лише на сервері; форма його не перевіряє і годинник пристрою не передає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** за годинника пристрою `07:00Z` → `422 OUTSIDE_BOOKING_WINDOW`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Час сервера й пристрою мають відрізнятися, тому не запускати браузер на хості з підміненим часом сервера.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — відмова за вікном завершує метод до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Час сервера й пристрою мають відрізнятися, тому не запускати браузер на хості з підміненим часом сервера.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — обидва порівняння меж строгі, тому суміжні інтервали не вважаються перетином.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (`11:00`–`12:00`) і D2 (`09:00`–`10:00`) → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — пошук перетину обмежено тією самою `RoomId`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — перетин шукається без урахування власника й дає `409 ROOM_UNAVAILABLE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1 (чуже X) і D2 (власне X) → `409 ROOM_UNAVAILABLE`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` — активні бронювання рахуються лише за `OwnerId` користувача сесії.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** за 5 активних бронювань користувача B запит A → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Чинний у коді ліміт — 3 (`appsettings.json:25`), тому 4–5 активних бронювань через застосунок не створити — додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`, `EndAt`, `Status` = `Confirmed`).

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Id` — серверний GUID; `OwnerId` із сесії; `TimeZone` з конфігу (`Europe/Warsaw`), `Status` = `Confirmed`, `Version` = 1, `CancelledAt` = `null`; `CreatedAt` і `UpdatedAt` — одна змінна; дати мають тип `DateTime`; вставка одна.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `id` — UUID і дорівнює `id` відповіді; `ownerId` = A (REQ-19.2.1); `timeZone` (REQ-19.5.1), `status` (REQ-19.6.1), `version` (REQ-19.7.1), `cancelledAt` (REQ-19.9.1) як в очікуванні; `createdAt` = `updatedAt` (REQ-19.8.1); тип дат BSON Date (REQ-19.10.1); документів N+1 (REQ-19.12).
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — обидві відмови завершують метод до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість документів = N.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:229` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` — усі три помилки знаходить локальна валідація, `FieldError` виводиться під відповідним полем.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — middleware авторизації виконується до розбору тіла ендпоінтом.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без cookie з полем `foo` → `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — тіло `409` складається зі сталих `code`, `message` і `fieldErrors.startTime`; дані знайденого бронювання не використовуються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — помилка серіалізується з полями `code`, `message`, `fieldErrors`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`; тіло містить `code` = `TITLE_REQUIRED`, `message`, `fieldErrors`.
- **Примітка для runtime:** Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:44-48` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:133-134` @ `80200fe` — клік встановлює `formOpen`, після чого рендериться модалка «Нове бронювання».
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** клік по кнопці відкриває форму.
- **Примітка для runtime:** У коді напис кнопки — «＋ Нове бронювання» з повноширинним плюсом U+FF0B, а не «+»; точний текстовий пошук із TC її не знайде.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` @ `80200fe` — після успіху `onCreated` закриває форму й показує «Бронювання створено ✓».
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** форма закрита; підтвердження показано (REQ-22.2.1) — воно зникає через 3,2 с.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` — нове бронювання додається в стан сторінки й рендериться на початку списку без перезавантаження.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** нове бронювання з’являється у «Мої бронювання» без перезавантаження.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Передумова «`RB-16` імплементована» в цій ревізії не виконується: список живе лише у стані сторінки, запиту на отримання бронювань немає (`BookingsPage.tsx:33-34`). Перевіряти на збірці з `RB-16`.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:43-75` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` — гілка помилки не змінює `fields`; скидання відбувається лише під час відкриття форми.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Бронювання X із заданими `id` і `ownerId` через застосунок не створити (обидва генерує сервер) — додати напряму в `bookings` з полями `_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `EndAt`, `Status` тощо.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` @ `80200fe` — `pending` вмикається до запиту й вимикається після відповіді; кнопка має `disabled={pending || …}`.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** кнопка вимкнена весь час до відповіді.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Під час запиту напис кнопки змінюється на «Бронюю…» (`CreateBookingModal.tsx:148`) — шукати її за `type="submit"`, а не за текстом «Забронювати».

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — невідоме поле відхиляється десеріалізацією; обробник ендпоінта й `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту (додаткове поле `foo`) кількість документів лишається N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — об’єкт не перетворюється на рядок, десеріалізація завершується помилкою; обробник ендпоінта й `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту (об’єкт у `title`) кількість документів лишається N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — дробове число не перетворюється на `int`, десеріалізація завершується помилкою; обробник ендпоінта й `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту (`attendeeCount` = `4.5`) кількість документів лишається N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — `id` немає в контракті, невідоме поле відхиляється десеріалізацією; обробник ендпоінта й `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту (клієнтський `id`) кількість документів лишається N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-10` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — об’єкт у `title` і невідомий ключ `$set` відхиляються десеріалізацією; обробник ендпоінта й `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів лишається N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — `title` і `description` лишаються рядками, змінюється лише обрізання країв.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** D1–D3 → `201`, значення у відповіді без змін.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — значення записуються як рядкові поля типізованого документа, не як запит.
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1–D3 → значення в документі без змін.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — назва обрізається, час переводиться в UTC (+1 год узимку).
- **Чому статичного аналізу недостатньо:** стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** у документі `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю. Поля в `bookings` зберігаються як `_id` (рядок UUID), `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` — за даними прикладу жодна перевірка не дає помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло проявляються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит із прикладу → `201`.
- **Примітка для runtime:** Серверний час застосунок бере з `TimeProvider.System` (`BookingFeatureExtensions.cs:13`), засобу задати його в коді немає. Потрібно підмінити час хоста або реєстрацію `TimeProvider`; без цього дати 2030 року дають `422 OUTSIDE_BOOKING_WINDOW`. Кімнату із заданим `id` через застосунок не створити й не змінити: є лише `GET /api/rooms`, а seed генерує випадкові UUID (`MockupRoomsSeed.cs:52`). Додати чи змінити документ напряму в `rooms`: `_id` (рядок), `Name`, `Capacity`, `IsActive`, `Color`. Seed теж створює «Сапфір», але місткістю 12 — у списку форми розрізняти за місткістю.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Mongo/MockupRoomsSeed.cs:18` @ `80200fe` — опція будується за шаблоном «{назва} · {місткість} місць».
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** у списку є опція «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — «Скасувати» — літерал; напис другої кнопки залежить від стану `pending`, початкове значення якого `false`.
- **Чому статичного аналізу недостатньо:** рендер і стан форми в браузері читанням коду не підтверджуються.
- **Перевірити в runtime:** у відкритій формі видно «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-54` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:61-72` @ `80200fe` — задано summary, схеми запиту й відповіді, вимогу cookie-автентифікації та коди 400, 401, 404, 409, 422 зі схемою `ApiErrorResponse`.
- **Чому статичного аналізу недостатньо:** показ у Scalar — рендер згенерованої специфікації.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно всі перелічені елементи.
- **Примітка для runtime:** Scalar доступний лише в середовищі `Development` (`OpenApiExtensions.cs:63`).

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
