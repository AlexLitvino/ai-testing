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
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11, 19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12`; `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API] · Додатково покриває: REQ-6.2.2 [API] · Додатково покриває: REQ-6.4.1 [API] · Додатково покриває: REQ-6.4.2 [API] · Додатково покриває: REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 95` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24`; `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54, 63-66`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:43-45`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 35-43`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-113` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182, 194`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182, 194`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124`; `frontend/src/features/bookings/createValidation.ts:43-45` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212`; `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`; `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`; `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`; `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51, 94` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72, 94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 207, 229, 239` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:39-40`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:66-71`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:61` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:132-135`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:70` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 132-134` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36`; `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75, 115-126` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101, 127-128, 142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 182`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 182`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83, 94` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-95`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-141` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56, 63-73` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-68` @ `80200fe` — зареєстровано без виключення зі специфікації; специфікація доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-68` @ `80200fe` — `GET /api/rooms` зареєстровано без виключення зі специфікації; специфікація доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки жорстко заданий у розмітці: «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не читає конфіг, а ендпоінта, що віддавав би його значення, в API немає. Після зміни конфігу збігається лише частина «до 3 активних броней».
- **Примітка для runtime:** Параметри розкладу — секція `Booking` у `appsettings.json:16-28`.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11, 19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12`; `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28` @ `80200fe`
- **Очікувано:** після зміни конфігу `D1` → `422 OUTSIDE_OFFICE_HOURS`, `D2` → `422 INVALID_TIME_RANGE`, `D3` → `422 OUTSIDE_BOOKING_WINDOW`, `D4` → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** правила беруть значення з конфігу, але через `IOptions` для `BookingOptions`: вони обчислюються один раз за життя процесу. Кроку перезапуску в TC немає, тому без нього `D1`–`D3` перевіряються за старими значеннями (09:00–18:00, 240 хв, 30 днів), і запити отримають `201`. Після перезапуску код повертає очікувані помилки. `D4` збігається в будь-якому разі: чинний ліміт уже 3.
- **Ризик поза умовами TC:** горизонт рахується як `nowUtc.AddDays(HorizonDays)` із подальшим переведенням в офісну дату (`BookingCreateValidation.cs:265`). Якщо між «зараз» і останнім днем горизонту переводять годинник, а запит надіслано близько офісної півночі, межа зсувається на добу: навесні о 23:30 приймається зайвий день, восени о 00:30 відхиляється останній дозволений. У runtime — неочікуваний `201` або `422 OUTSIDE_BOOKING_WINDOW` на межі.
- **Примітка для runtime:** Параметри — `OfficeOpen`, `OfficeClose`, `DurationMaxMinutes`, `HorizonDays`, `ActiveBookingLimit`; перевірити набори без перезапуску і з ним. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `D1`–`D5`: `ownerId` будь-якого типу в тілі → `201`, а не `400 INVALID_REQUEST`.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено двічі: атрибутом `JsonUnmappedMemberHandling.Disallow` і глобально в `Program.cs:14-17`. Десеріалізація завершується помилкою за будь-якого значення `ownerId`, запит отримує `400` — усі п'ять наборів не виконуються.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** запит із чужим `ownerId` приймається, `ownerId` у відповіді = користувач сесії (A).
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено двічі: атрибутом `JsonUnmappedMemberHandling.Disallow` і глобально в `Program.cs:14-17`. Десеріалізація завершується помилкою за будь-якого значення `ownerId`, запит отримує `400`, тому моделі бронювання з `ownerId` у відповіді немає. Сам власник у коді береться із сесії (`BookingFeatureExtensions.cs:54`), але до цього кроку виконання не доходить.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `201`; `ownerId` документа = користувач сесії (A).
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено двічі: атрибутом `JsonUnmappedMemberHandling.Disallow` і глобально в `Program.cs:14-17`. Десеріалізація завершується помилкою за будь-якого значення `ownerId`, запит отримує `400`, документ не створюється.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62` @ `80200fe`
- **Очікувано:** з двох одночасних запитів рівно один отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка перетину й вставка — дві окремі операції без транзакції, блокування чи унікального індексу (індекси в `BookingStore.cs:15-30` не унікальні; це прямо зазначено в коментарі на рядку 46). Обидва запити можуть пройти `HasOverlapAsync` до вставки іншого, і обидва отримають `201`. Проявляється не щоразу.
- **Примітка для runtime:** Повторити пару запитів багато разів, щоб спіймати гонку; між спробами видаляти створені бронювання. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62` @ `80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на 12:00–13:00.
- **Фактично:** перевірка перетину й вставка — дві окремі операції без транзакції, блокування чи унікального індексу (індекси в `BookingStore.cs:15-30` не унікальні; це прямо зазначено в коментарі на рядку 46). Обидва запити можуть пройти `HasOverlapAsync` до вставки іншого, і в БД з'являться два документи на той самий інтервал. Проявляється не щоразу.
- **Примітка для runtime:** Повторити пару запитів багато разів; між спробами видаляти створені бронювання. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** за 4 активних бронювань рівно один з одночасних запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у коді — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5: за 4 активних обидва запити отримають `422 ACTIVE_BOOKING_LIMIT`. Крім того, підрахунок і вставка не атомарні (`CreateBookingService.cs:53-94`): навіть із лімітом 5 обидва запити могли б пройти перевірку.
- **Примітка для runtime:** Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`). Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** після двох одночасних запитів у користувача рівно 5 активних confirmed-бронювань.
- **Фактично:** ліміт у коді — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5: обидва запити відхиляються, лишається 4 документи. Крім того, підрахунок і вставка не атомарні (`CreateBookingService.cs:53-94`): навіть із лімітом 5 обидва запити могли б пройти перевірку. Тоді документів було б 6.
- **Примітка для runtime:** Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`). Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** `D1`: 4 активних → `201`; `D2`: 5 активних → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у коді — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5: умова `activeCount >= 3` відхиляє `D1` з `422 ACTIVE_BOOKING_LIMIT`. `D2` збігається з очікуванням.
- **Примітка для runtime:** Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`). Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`
- **Очікувано:** `D1`: бронювання триває → `422 ACTIVE_BOOKING_LIMIT`; `D2`: одне з 5 завершилося → `201`.
- **Фактично:** завершені бронювання справді не рахуються (`EndAt > nowUtc`), але ліміт у коді — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5: у `D2` лишається 4 активних, і запит отримає `422 ACTIVE_BOOKING_LIMIT`. `D1` збігається з очікуванням.
- **Примітка для runtime:** Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`). Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Сесія діє 8 годин (`AuthFeatureExtensions.cs:33`): після переведення серверного часу на наступний день потрібен повторний вхід. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe`
- **Очікувано:** `D1` → `400 INVALID_REQUEST`; `D2`–`D10` → перша помилка за порядком перевірок.
- **Фактично:** `D1`: невідоме поле `foo` відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується. Для `D2`–`D10` порядок у коді відповідає очікуваному: кімната → `ROOM_INACTIVE` → назва → опис → учасники → інтервал → робочі години → вікно → ліміт → перетин; їх підтвердити в runtime.
- **Ризик поза умовами TC:** горизонт рахується як `nowUtc.AddDays(HorizonDays)` із подальшим переведенням в офісну дату (`BookingCreateValidation.cs:265`). Якщо між «зараз» і останнім днем горизонту переводять годинник, а запит надіслано близько офісної півночі, межа зсувається на добу: навесні о 23:30 приймається зайвий день, восени о 00:30 відхиляється останній дозволений. У runtime — неочікуваний `201` або `422 OUTSIDE_BOOKING_WINDOW` на межі.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`).

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`
- **Очікувано:** під полем «Кімната» підказка «Місткість: 4 осіб».
- **Фактично:** розмітка виводить назву кімнати й текст «· місткість: 4 осіб»: слово починається з малої літери, а перед ним стоять назва «Рубін» і роздільник. Дослівно підказка не збігається.
- **Примітка для runtime:** Кімнату «Рубін» місткістю 4 створює сід, але з випадковим `_id`; для цього TC `id` не важливий.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Поле `foo` відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Об'єкт у `title` відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Дробовий `attendeeCount` = `4.5` відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Клієнтське поле `id` відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-21`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5` @ `80200fe`
- **Очікувано:** `D1`, `D2` → `400 INVALID_REQUEST`.
- **Фактично:** Об'єкт у `title` (`D1`) або невідомий ключ `$set` (`D2`) відхиляється під час десеріалізації. Тіло з `INVALID_REQUEST` формує `JsonRequestExceptionHandler`, але виняток доходить до нього лише за `RouteHandlerOptions.ThrowOnBadRequest = true`. За замовчуванням це так тільки в `Development`, а в `Program.cs` параметр не задано. В інших середовищах відповідь — `400` без тіла, тобто без `code`. TC середовища не задає; у `Development` очікування виконується.
- **Примітка для runtime:** Зафіксувати `ASPNETCORE_ENVIRONMENT` і перевірити `Development` та інше середовище.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe`
- **Очікувано:** `D1`–`D3` → не `2xx`.
- **Фактично:** `D2`: `ConfigureHttpJsonOptions` не змінює `NumberHandling`, а стандартні web-налаштування ASP.NET Core мають `AllowReadingFromString`. Рядок `"4"` читається в `int? AttendeeCount` як число 4, і запит проходить як валідний — відповідь `201`. `D1` (число в `title`) і `D3` (масив у `title`) відхиляються з `400`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** `D1`–`D3`: кількість документів = N.
- **Фактично:** `D2`: `ConfigureHttpJsonOptions` не змінює `NumberHandling`, а стандартні web-налаштування ASP.NET Core мають `AllowReadingFromString`. Рядок `"4"` читається в `int? AttendeeCount` як число 4, і запит проходить як валідний і створює документ: N+1. У `D1` і `D3` запит відхиляється до запису.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108` @ `80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилок із `fieldErrors` (а `TITLE_REQUIRED` саме така) пишеться лише `booking create failed owner={OwnerId} fields={Fields}`, тобто власник і кількість полів. Коду чи іншої причини в записі немає.
- **Примітка для runtime:** Шукати в логах застосунку рядок рівня `Information` `booking create failed owner=… fields=1`. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`
- **Очікувано:** підказка «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».
- **Фактично:** у розмітці жорстко задано «до 3 активних броней»; решта тексту збігається. Чинний ліміт у конфігу теж 3.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній і не-UUID `roomId` дають помилку поля `roomId` і `400 INVALID_REQUEST` до пошуку кімнати.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1` і `D2` повертають не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` — відмова `400` повертається до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** для `D1` і `D2` кількість документів лишається N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95` @ `80200fe` — `Description` — nullable, відсутній ключ дає `null` без помилки; далі гілка `201`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `description` повертає `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `attendeeCount` дає помилку поля і `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `attendeeCount` повертає не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` — за відсутнього `attendeeCount` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `date` дає помилку поля і `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `date` повертає не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` — за відсутнього `date` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `startTime` дає помилку поля і `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `startTime` повертає не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` — за відсутнього `startTime` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `endTime` дає помилку поля і `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без `endTime` повертає не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94` @ `80200fe` — за відсутнього `endTime` метод завершується до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` @ `80200fe` — `Results.Created` формує `Location` із `booking.Id`; `BookingResponse` містить усі 16 полів без `_id`; поля скасування — `null`; відповідь будується з того самого об'єкта, що записано в БД.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `Location` = `/api/bookings/{id}`; є `id` (REQ-6.2.1), немає `_id` (REQ-6.2.2); присутні всі поля (REQ-6.4.1); поля скасування `null` (REQ-6.4.2); значення збігаються з документом (REQ-6.6).
- **Ризик поза умовами TC:** `createdAt`/`updatedAt` у відповіді беруться з об'єкта в пам'яті з точністю 100 нс (`CreateBookingService.cs:45, 87-88, 95`), а BSON Date зберігає мілісекунди. Якщо серверний час має частку, меншу за мілісекунду, значення у відповіді й документі не збіжаться (REQ-6.6). У runtime — зайві цифри після третього знака секунд у відповіді.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — 10:00–11:00 `Europe/Warsaw` у листопаді (UTC+1) конвертується в 09:00–10:00 UTC; `DateTimeKind.Utc` серіалізується з `Z`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 95` @ `80200fe` — відповідь будується лише зі створеного документа; чужі бронювання використовуються тільки в булевій перевірці перетину.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`, тіло не містить `id`, `title` і `ownerId` бронювання X.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — ендпоінт має `RequireAuthorization()`, а cookie-схема замінює redirect на `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** запит без cookie `rb.session` повертає `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24`; `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — маршрут `/bookings` загорнуто в `RequireAuth`, який без користувача рендерить `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54, 63-66`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:43-45`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — `ownerId` береться з claim `NameIdentifier` сесії; ролі ніде не перевіряються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `ownerId` у відповіді дорівнює ідентифікатору користувача A.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191` @ `80200fe` — `ListActiveAsync` фільтрує за `IsActive`, форма показує лише отриманий список.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** `D1`: «Сапфір» є у списку; `D2`: «Опал» відсутній.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 35-43`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-113` @ `80200fe` — сервер щоразу читає кімнату з БД і для неактивної повертає `422 ROOM_INACTIVE`; форма повторно список не завантажує і запит не блокує.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** після деактивації кімнати відповідь — `422`, `code` = `ROOM_INACTIVE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Деактивувати кімнату можна лише в БД: `IsActive` = `false`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` — за відсутності документа кімнати — `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — для `IsActive = false` — `422 ROOM_INACTIVE` до перевірки полів.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` — `Trim()` обрізає лише краї, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома пробілами.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94` @ `80200fe` — у документ записується результат `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — помилка виникає лише за довжини понад `TitleMaxLength` = 100: 100 символів проходять, 101 — `TITLE_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1` → `201`; `D2` → `422 TITLE_TOO_LONG`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` — `null`, відсутній, порожній і пробільний `title` дають `TITLE_REQUIRED`, статус `422`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`–`D4` → `422 TITLE_REQUIRED`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — форма обрізає назву й за порожнього значення завершує обробник до `createBooking`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** для `D1` і `D2` кількість документів лишається N.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — довжина рахується після `Trim()`, помилка — лише понад 1000.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D3` → `201`; `D2` → `422 DESCRIPTION_TOO_LONG`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — `null`, порожній і пробільний опис нормалізуються до `null`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `D1`–`D3`: `201`, `description` документа = `null`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182, 194`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис проходить лише `Trim()`, перетворення HTML чи Markdown немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2`: `201`, `description` збігається з надісланим.
- **Примітка для runtime:** У сирому JSON відповіді кутові дужки й лапки можуть бути екрановані як `\u003C`, `\u003E`, `\u0022`; порівнювати значення після розбору JSON. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182, 194`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94` @ `80200fe` — у документ записується опис після `Trim()` без інших перетворень.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `D1`, `D2`: `description` документа збігається з надісланим.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — `AttendeeCount < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`, статус `422`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` — значення понад місткість → `CAPACITY_EXCEEDED`, статус `422`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `CAPACITY_EXCEEDED`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124`; `frontend/src/features/bookings/createValidation.ts:43-45` @ `80200fe` — сервер бере місткість зі щойно прочитаного документа кімнати; форма звіряє 6 зі старою місткістю 8 і надсилає запит.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** після зменшення місткості до 4 — `422`, `code` = `CAPACITY_EXCEEDED`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Змінити місткість можна лише в БД: поле `Capacity`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — 1 і 8 за місткості 8 не потрапляють у жодну гілку помилки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2` → `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — тривалість рахується в межах однієї дати: 10:00 − 11:00 < 0 → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — у липні `Europe/Warsaw` = UTC+2, тож 10:00–11:00 → 08:00–09:00 UTC.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94` @ `80200fe` — у документ записуються вже конвертовані в UTC значення.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` — строгі формати `yyyy-MM-dd` і `HH:mm` відхиляють усі шість значень; сервіс сам повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`–`D6` → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` — форма надсилає дату й час рядками без перетворення за поясом пристрою, конвертацію виконує сервер.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `201`; у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212`; `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` — некратність 15 хв початку або кінця → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2` → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — межі 30 і 240 хв включні: 30 і 240 проходять, 15 і 255 — ні.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D3` → `201`; `D2`, `D4` → `422 INVALID_TIME_RANGE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`; `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — умова `startMin < open` не виконується для 09:00.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`; `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — умова `endMin > close` не виконується для 18:00.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` — інтервал 30 хв коректний, далі `startMin >= close` → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `OUTSIDE_OFFICE_HOURS`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя, початок до 09:00 і кінець після 18:00 дають `OUTSIDE_OFFICE_HOURS`; п'ятниця й понеділок проходять.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2`, `D5`, `D6` → `422 OUTSIDE_OFFICE_HOURS`; `D3`, `D4` → `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46` @ `80200fe` — відмова лише за `startAt < now + 30 хв`: рівно 30 хв проходить, на секунду менше — `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1` → `201`; `D2` → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** поточний час береться з частками секунди й не округлюється (`CreateBookingService.cs:45`, `BookingCreateValidation.cs:258-259`). Якщо запит `D1` обробляється навіть на мілісекунду пізніше за `08:00:00.000Z`, результат зміниться на `422 OUTSIDE_BOOKING_WINDOW`. Помітно, коли годинник не зупинено, а лише переведено на 08:00:00.
- **Примітка для runtime:** Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці; для `D1` час має бути зафіксований на `08:00:00.000Z`. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` — остання дата = офісна дата моменту `now + 30 днів`: для `D1`/`D2` це 2030-12-05, для `D3` — 2030-12-06.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D3` → `201`; `D2` → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** горизонт рахується як `nowUtc.AddDays(HorizonDays)` із подальшим переведенням в офісну дату (`BookingCreateValidation.cs:265`). Якщо між «зараз» і останнім днем горизонту переводять годинник, а запит надіслано близько офісної півночі, межа зсувається на добу: навесні о 23:30 приймається зайвий день, восени о 00:30 відхиляється останній дозволений. У runtime — неочікуваний `201` або `422 OUTSIDE_BOOKING_WINDOW` на межі.
- **Примітка для runtime:** Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`; `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно рахується за часом сервера (09:00 + 30 хв > 09:15); форма вікно не перевіряє і надсилає запит.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`, `code` = `OUTSIDE_BOOKING_WINDOW`.
- **Примітка для runtime:** Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51, 94` @ `80200fe` — відмова за вікном повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.
- **Примітка для runtime:** Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — перетин — `StartAt` строго раніше за `endAt` і `EndAt` строго пізніше за `startAt`, тож дотик меж не є перетином.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2` → `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — перетин шукається лише в межах `RoomId`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201` для кімнати Q.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — перетин перевіряється за кімнатою незалежно від власника; 0 або 1 активне бронювання не досягає ліміту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`, `D2` → `409 ROOM_UNAVAILABLE`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53` @ `80200fe` — рахуються лише бронювання з `OwnerId` користувача сесії.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201` за 5 активних бронювань користувача B.
- **Примітка для runtime:** Чинний у коді ліміт — 3, тож 4–5 активних бронювань одного власника через застосунок не створити; додати їх напряму в `bookings` (`OwnerId`, `RoomId`, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`). Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` — `id` — `Guid.NewGuid()`; `ownerId` — із сесії; `timeZone`, `Confirmed`, `1`, `null` і спільна мітка `stamp` задаються під час створення; дати мають тип `DateTime`; вставка одна.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість N+1 (REQ-19.12); `id` — UUID і збігається з відповіддю; `ownerId` = A (REQ-19.2.1); `timeZone` (REQ-19.5.1), `status` (REQ-19.6.1), `version` (REQ-19.7.1), `cancelledAt` (REQ-19.9.1); `createdAt` = `updatedAt` (REQ-19.8.1); дати мають тип BSON Date (REQ-19.10.1).
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72, 94` @ `80200fe` — обидві відмови (`422`, `409`) повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `D1`, `D2`: указані код і `code`, кількість документів = N.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 207, 229, 239` @ `80200fe` — локальна перевірка дає помилки `title`, `description`, `attendeeCount`, а форма виводить їх під відповідними полями.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** помилка показана: `D1` — біля «Назва зустрічі», `D2` — біля «Опис», `D3` — біля «Учасників».
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один; за місткості 12 набір `D3` помилки не дасть.

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Program.cs:39-40`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — авторизація виконується в middleware до прив'язки тіла запиту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `401`, а не `400`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:66-71`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:61` @ `80200fe` — тіло `409` складається з фіксованих текстів і поля `startTime`, даних чужого бронювання в ньому немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `409`, `code` = `ROOM_UNAVAILABLE`; тіло без `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:132-135`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:70` @ `80200fe` — помилка серіалізується з `ApiErrorResponse(Code, Message, FieldErrors)`, для порожньої назви `fieldErrors.title` заповнено.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `422`; тіло містить `code` = `TITLE_REQUIRED`, `message`, `fieldErrors`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 132-134` @ `80200fe` — кнопка встановлює `formOpen = true`, модалка має заголовок «Нове бронювання».
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** натискання кнопки відкриває форму «Нове бронювання».
- **Примітка для runtime:** У коді напис — «＋ Нове бронювання» з повноширинним плюсом `＋` (U+FF0B), а не `+`; пошук за точним текстом із TC кнопку не знайде.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36`; `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` — після успішної відповіді `onCreated` закриває форму і встановлює toast «Бронювання створено ✓».
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** форма закрита; показано підтвердження (REQ-22.2.1).
- **Примітка для runtime:** Toast зникає через 3,2 с (`window.setTimeout(…, 3200)`). Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` @ `80200fe` — нове бронювання додається на початок списку в стані сторінки без перезавантаження.
- **Чому статичного аналізу недостатньо:** поява рядка залежить від рендеру, а передумова про `RB-16` у цій ревізії не виконана.
- **Перевірити в runtime:** нове бронювання видно у «Мої бронювання» без перезавантаження.
- **Примітка для runtime:** У цій ревізії немає `GET /api/bookings`: список живе лише в стані сторінки й зникає після перезавантаження. TC виконувати на збірці з `RB-16`. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75, 115-126` @ `80200fe` — гілка помилки змінює лише `fieldErrors` і `banner`; `fields` скидаються тільки під час відкриття форми.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Наявні бронювання з умови (чужі, з фіксованим `id` або понад чинний ліміт 3) додати напряму в `bookings`: `_id`, `OwnerId`, `RoomId` — рядки, `StartAt`/`EndAt` — BSON Date в UTC, `Status` = `Confirmed`.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101, 127-128, 142-149` @ `80200fe` — `pending` вмикається перед запитом і вимикається у `finally`; кнопка має `disabled={pending || …}`.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** кнопка вимкнена весь час до отримання відповіді.
- **Примітка для runtime:** Під час запиту напис кнопки змінюється на «Бронюю…»; шукати її не за текстом «Забронювати», а, наприклад, за `type="submit"`. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою; «Сапфір» із сіду прибрати або перейменувати, щоб у списку був один. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — поле `foo` спричиняє помилку десеріалізації до виклику обробника, тож `InsertAsync` не виконується.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — об'єкт у `title` спричиняє помилку десеріалізації до виклику обробника, тож `InsertAsync` не виконується.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — дробовий `attendeeCount` = `4.5` спричиняє помилку десеріалізації до виклику обробника, тож `InsertAsync` не виконується.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — клієнтське поле `id` спричиняє помилку десеріалізації до виклику обробника, тож `InsertAsync` не виконується.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів лишається N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-20`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — обидва набори спричиняють помилку десеріалізації до виклику обробника.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `D1`, `D2`: кількість документів лишається N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 182`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — `title` і `description` проходять лише `Trim()` і повертаються як рядки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `D1`–`D3`: `201`, значення поля збігається з надісланим.
- **Примітка для runtime:** У сирому JSON відповіді кутові дужки й лапки можуть бути екрановані як `\u003C`, `\u003E`, `\u0022`; порівнювати значення після розбору JSON. Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 182`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94` @ `80200fe` — значення записуються як звичайні рядкові поля типізованого документа.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `D1`–`D3`: значення поля в документі збігається з надісланим.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83, 94` @ `80200fe` — назва обрізається, 10:00–11:00 Варшави конвертується в 09:00–10:00 UTC.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB або його відсутність читанням коду не підтверджується.
- **Перевірити в runtime:** `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці. Фактичні імена полів у `bookings` — PascalCase (`Title`, `OwnerId`, `StartAt`), а `id` збережено як `_id` (`BookingDocument.cs:7-38`).

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-95`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-141` @ `80200fe` — приклад проходить усі перевірки: до початку година, 4 ≤ 8, 0 активних бронювань.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді з'являються лише під час виконання HTTP-запиту.
- **Перевірити в runtime:** `201`.
- **Примітка для runtime:** Кімнату з указаними в TC `id` і місткістю через застосунок не створити: для кімнат є лише `GET /api/rooms`, а сід (`MockupRoomsSeed.cs:16-23`) дає «Сапфір» із випадковим `_id` і місткістю 12. Додати документ напряму в `rooms` (`_id`, `Name`, `Capacity`, `IsActive`, `Color`) після першого старту застосунку, бо сід перезаписує місткість кімнати з такою самою назвою. Застосунок бере час із `TimeProvider.System` (`BookingFeatureExtensions.cs:13`, `CreateBookingService.cs:45`), налаштування для його задання немає — потрібен системний час хоста чи контейнера або підміна `TimeProvider` у тестовій збірці.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — шаблон опції — `{room.name} · {room.capacity} місць`.
- **Чому статичного аналізу недостатньо:** видимий стан залежить від рендеру та дій користувача в браузері.
- **Перевірити в runtime:** у полі «Кімната» є опція «Рубін · 4 місць».
- **Примітка для runtime:** Кімнату «Рубін» місткістю 4 створює сід (`MockupRoomsSeed.cs:18`).

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — обидві кнопки є у футері модалки; «Скасувати» — фіксований текст, «Забронювати» показується, коли запит не виконується.
- **Чому статичного аналізу недостатньо:** напис кнопки надсилання залежить від стану `pending` («Бронюю…» під час запиту).
- **Перевірити в runtime:** у відкритій формі є кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56, 63-73` @ `80200fe` — для ендпоінта задано summary, тип запиту, `BookingResponse` для `201` і `ApiErrorResponse` для `400`, `401`, `404`, `409`, `422`; вимогу cookie-автентифікації додає трансформер.
- **Чому статичного аналізу недостатньо:** показ у Scalar — результат рендеру згенерованої специфікації.
- **Перевірити в runtime:** Scalar для `POST /api/bookings` показує summary, схеми запиту й відповіді, вимогу автентифікації та всі п'ять кодів помилок зі схемою `{code, message, fieldErrors}`.
- **Примітка для runtime:** Scalar і специфікація доступні лише в `Development` (`OpenApiExtensions.cs:63-66`).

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
