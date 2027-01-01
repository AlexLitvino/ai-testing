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
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95` @ `80200fe` |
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
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-64` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:94` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-113` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:54` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` + `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/createValidation.ts:80-93` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-140` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:137-151` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` @ `80200fe`; специфікація доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `frontend/src/features/bookings/api.ts:39-41` @ `80200fe`; `GET /api/rooms`, специфікація доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки захардкоджено в розмітці: «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Frontend не отримує конфіг із сервера, тож зміна годин і тривалості на текст не впливає; збігається лише ліміт 3.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fe`
- **Очікувано:** після зміни параметра в конфігу сервер застосовує нове значення: D1 `422 OUTSIDE_OFFICE_HOURS`, D2 `422 INVALID_TIME_RANGE`, D3 `422 OUTSIDE_BOOKING_WINDOW`, D4 `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** параметри винесено в конфіг, але сервіс читає їх через `IOptions` (секція `Booking`): значення фіксується при першому зверненні й не оновлюється до перезапуску. Кроку перезапуску в TC немає, тому без нього D1, D2 і D3 повернуть `201` за старими значеннями (09:00–18:00, 240 хв, 30 днів). D4 дає очікуваний код і без зміни, бо чинний ліміт уже 3.
- **Решта очікувань:** після перезапуску з новим конфігом гілки `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-268` і `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54` дають очікувані коди для D1–D4; перевірити обидва варіанти — без перезапуску й після нього.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `ownerId` у тілі ігнорується, усі набори D1–D5 → `201`.
- **Фактично:** `ownerId` немає в `CreateBookingRequest`, а `JsonUnmappedMemberHandling.Disallow` (на класі й глобально) відхиляє будь-яке незадеклароване поле на етапі десеріалізації → `400`. Винятку для `ownerId` немає; тип значення не важить, тож не проходить жоден набір D1–D5.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A).
- **Фактично:** `ownerId` немає в `CreateBookingRequest`, а `JsonUnmappedMemberHandling.Disallow` (на класі й глобально) відхиляє будь-яке незадеклароване поле на етапі десеріалізації → `400`, тому бронювання й поля `ownerId` у відповіді немає.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `201`, у документі `ownerId` = користувач сесії (A).
- **Фактично:** `ownerId` немає в `CreateBookingRequest`, а `JsonUnmappedMemberHandling.Disallow` (на класі й глобально) відхиляє будь-яке незадеклароване поле на етапі десеріалізації → `400`, тому документ не створюється — перевіряти нічого.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка перетину (`HasOverlapAsync`) і вставка (`InsertAsync`) — окремі операції без транзакції, блокування чи унікального індексу; це визнано в коментарі `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46`. Обидва запити можуть пройти перевірку до першої вставки й обидва отримати `201`. Проявляється не щоразу.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`
- **Очікувано:** рівно один `Confirmed`-документ кімнати R на `12:00`–`13:00`.
- **Фактично:** перевірка перетину (`HasOverlapAsync`) і вставка (`InsertAsync`) — окремі операції без транзакції, блокування чи унікального індексу; це визнано в коментарі `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46`. Обидва запити можуть пройти перевірку до першої вставки, і в `bookings` з'являться два документи на один слот. Проявляється не щоразу.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`
- **Очікувано:** за 4 активних бронювань рівно один із двох одночасних запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт у конфігу й за замовчуванням — 3, а не 5, відмова настає за `activeCount >= 3`. За 4 наявних бронювань обидва запити отримають `422 ACTIVE_BOOKING_LIMIT`, жоден — `201`. Навіть за ліміту 5 підрахунок і вставка не атомарні, тож обидва запити могли б отримати `201`.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`
- **Очікувано:** після двох одночасних запитів у користувача рівно 5 активних confirmed-бронювань.
- **Фактично:** чинний ліміт у конфігу й за замовчуванням — 3, а не 5, відмова настає за `activeCount >= 3`. Обидва запити відхиляються, і в БД лишається 4 документи. Навіть за ліміту 5 неатомарність підрахунку й вставки допускає 6.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`
- **Очікувано:** D1: за 4 активних бронювань → `201`; D2: за 5 → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт у конфігу й за замовчуванням — 3, а не 5, відмова настає за `activeCount >= 3`. D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 коду відповідає.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` @ `80200fe`
- **Очікувано:** D1: бронювання триває → `422 ACTIVE_BOOKING_LIMIT`; D2: бронювання завершилося → `201`.
- **Фактично:** чинний ліміт у конфігу й за замовчуванням — 3, а не 5, відмова настає за `activeCount >= 3`. У D2 після завершення одного бронювання лишаються 4 активні, тож відповідь — `422` замість `201`. Сам підрахунок коректний: враховуються бронювання з `EndAt > now`, D1 коду відповідає.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe`
- **Очікувано:** повертається перша помилка за порядком; D1 (`foo` + неіснуюча кімната) → `400 INVALID_REQUEST`.
- **Фактично:** D1: у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає, тому `code` у D1 гарантований лише в `Development`.
- **Решта очікувань:** порядок перевірок для D2–D10 коду відповідає (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128`, код — від першої помилки `:290`); перевірити в runtime усі набори.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`
- **Очікувано:** під полем «Кімната» показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем рендериться мітка кімнати й текст «· місткість: 4 осіб»: з малої літери, з крапкою-роздільником і назвою «Рубін» перед ним. Дослівного тексту «Місткість: 4 осіб» немає.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`
- **Очікувано:** невідоме поле `foo` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** невідоме поле `foo`: запит відхиляється на десеріалізації, але у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає. Статус `400` очікуваний у будь-якому середовищі, `code` — лише в `Development`.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`
- **Очікувано:** об'єкт у `title` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** об'єкт у `title`: запит відхиляється на десеріалізації, але у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає. Статус `400` очікуваний у будь-якому середовищі, `code` — лише в `Development`.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`
- **Очікувано:** дробовий `attendeeCount` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** дробовий `attendeeCount`: запит відхиляється на десеріалізації, але у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає. Статус `400` очікуваний у будь-якому середовищі, `code` — лише в `Development`.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`
- **Очікувано:** клієнтський `id` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** клієнтський `id`: запит відхиляється на десеріалізації, але у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає. Статус `400` очікуваний у будь-якому середовищі, `code` — лише в `Development`.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`
- **Очікувано:** D1 (`{"$ne": null}` у `title`) і D2 (ключ `$set`) → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** D1 (`{"$ne": null}` у `title`) і D2 (ключ `$set`): запит відхиляється на десеріалізації, але у коді немає налаштування `RouteHandlerOptions.ThrowOnBadRequest`. За замовчуванням у `Development` помилка десеріалізації стає винятком, і `JsonRequestExceptionHandler` повертає `400` з `code` = `"INVALID_REQUEST"`. В інших середовищах фреймворк сам повертає `400` без тіла, тобто без `code`. TC середовища не задає. Статус `400` очікуваний у будь-якому середовищі, `code` — лише в `Development`.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** D1–D3 → не `2xx`.
- **Фактично:** HTTP-опції JSON у ASP.NET Core базуються на `JsonSerializerDefaults.Web` з `NumberHandling.AllowReadingFromString`, а `Program.cs` змінює лише `UnmappedMemberHandling`. Рядок `"4"` у D2 читається як число 4, і запит отримує `201`.
- **Решта очікувань:** D1 (`title` = `123`) і D3 (`title` = масив) відхиляються десеріалізатором з `400`; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** D1–D3: кількість документів = N.
- **Фактично:** HTTP-опції JSON у ASP.NET Core базуються на `JsonSerializerDefaults.Web` з `NumberHandling.AllowReadingFromString`, а `Program.cs` змінює лише `UnmappedMemberHandling`. Рядок `"4"` у D2 читається як число 4, і створюється документ: кількість = N+1.
- **Решта очікувань:** для D1 і D3 десеріалізація падає до обробника, кількість має лишитися N; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` @ `80200fe`
- **Очікувано:** після `422 TITLE_REQUIRED` на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** за наявності `FieldErrors` `LogRejected` пише лише `booking create failed owner={OwnerId} fields={Fields}` — власника й кількість полів. Код `TITLE_REQUIRED` у запис не потрапляє, причину відмови з логу не визначити.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`
- **Очікувано:** підказка закінчується на «до 5 активних броней».
- **Фактично:** текст захардкоджено зі значенням «до 3 активних броней»; решта підказки збігається. Ліміт у конфігу теж 3, а не 5.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `ValidateStructure` додає помилку поля `roomId`, сервіс повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** відповідь для D1 (без ключа) і D2 (`"not-a-uuid"`) — не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки поля `roomId` метод завершується до `InsertAsync`, вставка — лише наприкінці успішного шляху.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів у `bookings` після запиту для D1 (без ключа) і D2 (`"not-a-uuid"`) дорівнює N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95` @ `80200fe` — `Description` — nullable без перевірки обов'язковості; відсутній ключ дає `null`, шлях веде до `201`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без ключа `description` повертає `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `ValidateStructure` додає помилку поля `attendeeCount`, сервіс повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** відповідь на запит без ключа `attendeeCount` — не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки поля `attendeeCount` метод завершується до `InsertAsync`, вставка — лише наприкінці успішного шляху.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів у `bookings` після запиту на запит без ключа `attendeeCount` дорівнює N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `ValidateStructure` додає помилку поля `date`, сервіс повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** відповідь на запит без ключа `date` — не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки поля `date` метод завершується до `InsertAsync`, вставка — лише наприкінці успішного шляху.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів у `bookings` після запиту на запит без ключа `date` дорівнює N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `ValidateStructure` додає помилку поля `startTime`, сервіс повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** відповідь на запит без ключа `startTime` — не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки поля `startTime` метод завершується до `InsertAsync`, вставка — лише наприкінці успішного шляху.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів у `bookings` після запиту на запит без ключа `startTime` дорівнює N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `ValidateStructure` додає помилку поля `endTime`, сервіс повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** відповідь на запит без ключа `endTime` — не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — за помилки поля `endTime` метод завершується до `InsertAsync`, вставка — лише наприкінці успішного шляху.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів у `bookings` після запиту на запит без ключа `endTime` дорівнює N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Results.Created` формує `Location` = `/api/bookings/{id}` з `id` тіла; `BookingResponse` має всі 16 полів, поля `_id` немає; поля скасування — `null`; відповідь будується з того самого об'єкта, що вставляється в БД.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `Location` збігається з `id` тіла; `id` є (REQ-6.2.1), `_id` немає (REQ-6.2.2); усі поля присутні (REQ-6.4.1); поля скасування `null` (REQ-6.4.2); значення відповіді й документа збігаються (REQ-6.6).
- **Ризик поза умовами TC:** відповідь будується з об'єкта в пам'яті, де `createdAt`/`updatedAt` мають точність 100 нс, а BSON Date зберігає мілісекунди. За зафіксованого часу `08:00:00.000` з передумови значення збігаються; якщо серверний годинник «іде», `createdAt`/`updatedAt` у відповіді матимуть зайві знаки після мілісекунд порівняно з документом (REQ-6.6).
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.
- **Підпункти:** REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] — той самий статус, окремих карток немає.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — час конвертується з `Europe/Warsaw` в UTC, у відповіді задано `DateTimeKind.Utc`, що серіалізується із `Z`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `startAt`/`endAt` із `Z` відповідають `2030-11-05T09:00:00Z` і `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fe` — відповідь будується лише з новоствореного документа; дані знайдених чужих бронювань у неї не потрапляють.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title`, `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — ендпоінт вимагає авторизації; подію cookie-редиректу замінено на `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без cookie сесії повертає `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — `/bookings` загорнуто в `RequireAuth`; без користувача виконується `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — `RequireAuthorization()` без вимог до ролей; `ownerId` береться з `ClaimTypes.NameIdentifier` сесії.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `ownerId` у відповіді = ідентифікатор користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-64` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — `GET /api/rooms` повертає лише кімнати з `IsActive`; форма рендерить весь отриманий список із місткістю.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** D1: «Сапфір» є в списку; D2: «Опал» відсутня.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` — кімната читається з БД на кожен `POST`; неактивна дає `422 ROOM_INACTIVE`. Форма не перезавантажує список і не блокує відправку.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** після деактивації R відповідь — `422`, `code` = `"ROOM_INACTIVE"`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` — відсутня кімната → `ROOM_NOT_FOUND`, статус 404.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `404`, `code` = `"ROOM_NOT_FOUND"`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — `IsActive = false` → `ROOM_INACTIVE`, статус 422.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ROOM_INACTIVE"`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — застосовується лише `Trim()`; внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома пробілами.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — у документ записується значення після `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** у документі назва = `"Sprint   planning"`.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — відхиляється довжина строго понад 100: 100 символів проходять, 101 → `TITLE_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` — `null` (також відсутній ключ) і порожнє після `Trim()` значення → `TITLE_REQUIRED`; на етапі структури `title` не перевіряється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — порожня після `trim()` назва дає локальну помилку, `onSubmit` завершується до виклику API.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** D1 і D2: кількість документів дорівнює N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — довжина рахується після `Trim()`, відхиляється строго понад 1000.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 → `201`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — `null`, порожній і пробільний опис нормалізується в `null`, який передається в документ.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** D1–D3: опис у документі = `null`.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис лише обрізається по краях, вміст не перетворюється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1, D2: `201`, `description` без змін. Порівнювати розпарсений JSON: у сирому тілі кутові дужки можуть бути екрановані як `\u003C`/`\u003E`.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — у документ записується опис після `Trim()` без перетворення вмісту.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** D1, D2: опис у документі збігається з надісланим.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — значення менше 1 → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ATTENDEE_COUNT_OUT_OF_RANGE"`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` — значення понад місткість → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"CAPACITY_EXCEEDED"`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:94` @ `80200fe` — сервер звіряє кількість із місткістю щойно прочитаної кімнати; клієнт перевіряє за завантаженою раніше місткістю 8, тож запит із 6 учасниками надсилається.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** після зміни місткості на 4 відповідь — `422`, `code` = `"CAPACITY_EXCEEDED"`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — межі 1 і `roomCapacity` включні.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 (`1`) і D2 (`8`) → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — тривалість рахується в межах однієї дати; `11:00`–`10:00` дає −60 хв → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — конвертація через `TimeZoneInfo` враховує літній час (UTC+2).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — у документ записуються UTC-значення, обчислені з урахуванням літнього часу.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** початок = `2030-07-02T08:00:00Z`, кінець = `2030-07-02T09:00:00Z`.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — строгий парсинг `yyyy-MM-dd` і `HH:mm`; усі шість значень не парсяться → `400 INVALID_REQUEST` із сервісу (не залежить від середовища).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — форма надсилає дату й час рядками без перетворення за поясом пристрою; сервер трактує їх у `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** за пояса `America/New_York` у документі `2030-11-06T09:00:00Z` і `2030-11-06T10:00:00Z`.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` — будь-який час, не кратний 15 хв, → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — межі 30 і 240 хв включні; 15 і 255 хв відхиляються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1, D3 → `201`; D2, D4 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — відхиляється лише початок раніше за відкриття; `09:00` дозволено.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — відхиляється лише кінець пізніше за закриття; `18:00` дозволено.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` — інтервал 30 хв проходить перевірку тривалості, далі `18:00`–`18:30` → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"OUTSIDE_OFFICE_HOURS"`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя відхиляються; у будні перевіряються межі `09:00`–`18:00`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` — `startAt` порівнюється строго з `now + 30 хв`: рівно 30 хв дозволено, на секунду менше — ні.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** порівняння враховує частки секунди. Якщо серверний час не зафіксовано рівно на `08:00:00.000`, а він іде далі (наприклад, `08:00:00.200`), D1 отримає `422 OUTSIDE_BOOKING_WINDOW` замість `201`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` — гранична дата — офісна дата моменту `now + 30 днів`: для D1/D2 це `2030-12-05`, для D3 — `2030-12-06`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1, D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** додаються 30 діб по 24 год в UTC, а не 30 календарних днів. Якщо в діапазон потрапляє переведення годинника, біля опівночі за Варшавою гранична дата зсувається на день. Дати TC (листопад–грудень) переведення не містять.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-113` @ `80200fe` — вікно рахується за серверним `TimeProvider`; клієнт вікно не перевіряє й надсилає запит.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** за годинника пристрою `07:00Z` відповідь — `422`, `code` = `"OUTSIDE_BOOKING_WINDOW"`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — помилка вікна за серверним часом завершує метод до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — умови перетину строгі (`StartAt` раніше за новий `endAt`, `EndAt` пізніше за новий `startAt`), суміжні інтервали не збігаються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:54` @ `80200fe` — перетин шукається лише в межах того самого `RoomId`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит на кімнату Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — перетин із будь-яким `Confirmed`-бронюванням кімнати, незалежно від власника, → `409 ROOM_UNAVAILABLE`; у D2 одне активне бронювання не досягає ліміту 3.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.
- **Ризик поза умовами TC:** перевірки ліміту й перетину та вставка — окремі операції без транзакції (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-94`). За послідовних кроків TC не проявляється; за паралельних запитів можливі зайві бронювання — помітно за двома `201` на один слот або понад ліміт.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` — підрахунок фільтрується за `OwnerId` користувача сесії; чужі бронювання не враховуються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** користувач A без бронювань отримує `201`.
- **Ризик поза умовами TC:** перевірки ліміту й перетину та вставка — окремі операції без транзакції (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-94`). За послідовних кроків TC не проявляється; за паралельних запитів можливі зайві бронювання — помітно за двома `201` на один слот або понад ліміт.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` — документ створюється із серверним `Guid.NewGuid()`, власником із сесії, `Europe/Warsaw`, `Confirmed`, версією 1, однаковою міткою часу для створення й оновлення; дати мають тип `DateTime`; `InsertOneAsync` викликається один раз.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість = N+1 (REQ-19.12); `id` — UUID із відповіді; власник = A (REQ-19.2.1); `timeZone` (REQ-19.5.1), `status` (REQ-19.6.1), `version` (REQ-19.7.1), `cancelledAt` = `null` (REQ-19.9.1); `createdAt` = `updatedAt` (REQ-19.8.1); чотири дати — BSON Date (REQ-19.10.1).
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.
- **Підпункти:** REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] — той самий статус, окремих карток немає.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — помилка валідації та перетин завершують метод до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** D1 (`422 TITLE_REQUIRED`) і D2 (`409 ROOM_UNAVAILABLE`): кількість = N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241` + `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` — усі три набори перехоплює клієнтська валідація, помилка передається у `FieldError` під відповідним полем.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — middleware авторизації виконується до десеріалізації тіла, тож невідоме поле не аналізується.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит без сесії з `foo` → `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — `409` містить лише загальний текст і `fieldErrors.startTime`; дані знайденого бронювання у відповідь не передаються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — помилка серіалізується з `ApiErrorResponse` з полями `code`, `message`, `fieldErrors`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** `422`; `code` = `"TITLE_REQUIRED"`, є `message` і `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79` @ `80200fe` — натискання кнопки встановлює `formOpen`, модалка «Нове бронювання» рендериться за `open`.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** натискання відкриває форму «Нове бронювання». На кнопці повноширинний плюс «＋» (U+FF0B), а не «+»: врахувати під час пошуку за текстом.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` + `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` — після успіху `onCreated` закриває форму й показує toast «Бронювання створено ✓» на 3,2 с.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** після `201` форма закрита; показано підтвердження (REQ-22.2.1) — перевіряти одразу, бо toast зникає через 3,2 с.
- **Підпункти:** REQ-22.2.1 [UI] — той самий статус, окремих карток немає.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` — нове бронювання додається на початок списку в стані сторінки без перезавантаження. Запиту списку з сервера (`RB-16`) у цій ревізії немає.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** на середовищі з `RB-16` нове бронювання з'являється у «Мої бронювання» без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` + `frontend/src/features/bookings/createValidation.ts:80-93` @ `80200fe` — за помилки API змінюються лише помилки й банер; `fields` не скидаються, форма лишається відкритою.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` — `pending` вмикається до запиту й вимикається після відповіді; кнопка має `disabled={pending || …}`.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру й взаємодії в браузері, по коду не доводиться.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді. Її текст на цей час змінюється на «Бронюю…» — шукати не лише за текстом «Забронювати».

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — невідоме поле `foo`: помилка десеріалізації виникає до виклику обробника, тому `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — об'єкт у `title`: помилка десеріалізації виникає до виклику обробника, тому `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — дробовий `attendeeCount`: помилка десеріалізації виникає до виклику обробника, тому `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — клієнтський `id`: помилка десеріалізації виникає до виклику обробника, тому `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — D1 (`{"$ne": null}` у `title`) і D2 (ключ `$set`): помилка десеріалізації виникає до виклику обробника, тому `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — рядки лише обрізаються по краях і повертаються як є; у JSON-тілі вони — звичайні рядкові значення.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** D1–D3: `201`, значення без змін. Порівнювати розпарсений JSON: у сирому тілі кутові дужки й лапки можуть бути екрановані.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80` @ `80200fe` — рядки записуються як звичайні рядкові поля типізованого документа, без інтерпретації.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** D1–D3: значення в документі збігаються з надісланими.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` — назва обрізається, час конвертується в UTC; старт через 60 хв проходить мінімальні 30 хв.
- **Чому статичного аналізу недостатньо:** фактичний запис (або його відсутність) у MongoDB проявляється лише при виконанні.
- **Перевірити в runtime:** у документі назва = `"Planning meeting"`, `2030-11-05T09:00:00Z`, `2030-11-05T10:00:00Z`.
- **Імена полів у БД:** класи документів не мають мапінгу імен, тому поля зберігаються в PascalCase (`OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`), а `id` — як `_id` (рядок). Запити до БД у runtime будувати за цими іменами.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-140` @ `80200fe` — дані прикладу проходять усі перевірки до `201`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання HTTP-запиту та стану БД; статично підтверджено лише гілку коду.
- **Перевірити в runtime:** запит із прикладу тікета → `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — шаблон опції — `{room.name} · {room.capacity} місць`.
- **Чому статичного аналізу недостатньо:** текст опції формується динамічно з даних `GET /api/rooms`.
- **Перевірити в runtime:** опція має вигляд «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:137-151` @ `80200fe` — «Скасувати» — статичний текст; «Забронювати» показується, коли запит не виконується (`pending ? "Бронюю…" : "Забронювати"`).
- **Чому статичного аналізу недостатньо:** текст кнопки надсилання залежить від стану `pending`, тож підтверджується рендером.
- **Перевірити в runtime:** у відкритій формі видно кнопки «Скасувати» і «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — задано summary, `Accepts`, `Produces` для 201 і кодів 400/401/404/409/422 зі спільною `ApiErrorResponse`; вимогу cookie-автентифікації додає operation transformer.
- **Чому статичного аналізу недостатньо:** показ у Scalar — рендер згенерованої специфікації. Scalar доступний лише в `Development` (`backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-73`).
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно summary, схеми запиту й відповіді, автентифікацію та всі п'ять кодів помилок зі схемою `{code, message, fieldErrors}`.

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
