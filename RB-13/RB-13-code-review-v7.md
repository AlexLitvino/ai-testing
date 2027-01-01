# Create room booking — Code Review

Тікет: `RB-13`
Тест-кейси: `RB-13-test-cases-v6.md`
PR Summary: `RB-13-pr-summary-v10.md`
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fe`
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API] · Додатково покриває: REQ-6.2.2 [API] · Додатково покриває: REQ-6.4.1 [API] · Додатково покриває: REQ-6.4.2 [API] · Додатково покриває: REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-33` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83,94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30,46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30,46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,203-242` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136,283-292` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47,85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79,133-134` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36,51-83` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49,98-108` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83,94` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Program.cs:36,43` @ `80200fe` — операцію зареєстровано й не виключено; специфікація доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `backend/Neovercity.RoomBooking.Api/Program.cs:36,42` @ `80200fe` — `GET /api/rooms` зареєстровано й не виключено; специфікація доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** підказка — жорстко заданий текст «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не читає конфіг: ні `GET /api/rooms`, ні інший виклик форми його не повертає. Після зміни годин і тривалості текст лишиться старим.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fe`
- **Очікувано:** після зміни параметра в конфігу запит одразу отримує `422` з кодом набору D1–D4.
- **Фактично:** самі правила беруть значення з `BookingOptions` і для всіх наборів дають очікувані коди. Але сервіс отримує їх через `IOptions` (тип `BookingOptions`), значення якого кешується на час життя процесу. Кроку перезапуску в TC немає, тож без нього D1–D3 перевірятимуться за старими значеннями (розбіжність за правилом 11). D4 збігається з чинним у коді лімітом 3, тому дасть `422 ACTIVE_BOOKING_LIMIT` і без зміни конфігу. В runtime: перевірити D1–D4 без перезапуску та після нього.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** усі набори D1–D5 (`ownerId` як рядок, число, `null`, об'єкт, масив) → `201`.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі та глобально в `Program.cs`). Запит із `ownerId` будь-якого типу падає на десеріалізації з `400`, бронювання не створюється. Не проходить жоден із п'яти наборів.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії A.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі та глобально в `Program.cs`). Запит із `ownerId` будь-якого типу падає на десеріалізації з `400`, бронювання не створюється. Відповіді з `ownerId` не буде.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** код `201`, у документі `ownerId` дорівнює користувачу сесії A.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі та глобально в `Program.cs`). Запит із `ownerId` будь-якого типу падає на десеріалізації з `400`, бронювання не створюється. Документа для перевірки не буде. Поле власника в документі, за кодом, зветься `OwnerId`, а `id` — `_id`.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30,46-62` @ `80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** між `HasOverlapAsync` і `InsertAsync` немає ні транзакції, ні блокування, ні унікального індексу (індекси в `BookingStore` звичайні). Це прямо зазначено в коментарі коду (рядок 46). Обидва паралельні запити можуть пройти перевірку до вставки. Тоді обидва отримають `201`. В runtime повторити паралельний запуск багато разів: розбіжність проявляється не щоразу.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30,46-62` @ `80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на цей інтервал.
- **Фактично:** між `HasOverlapAsync` і `InsertAsync` немає ні транзакції, ні блокування, ні унікального індексу (індекси в `BookingStore` звичайні). Це прямо зазначено в коментарі коду (рядок 46). Обидва паралельні запити можуть пройти перевірку до вставки. Тоді збережуться два документи. Для пошуку в БД, за кодом, використовувати `RoomId`, `Status`, `StartAt`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у `appsettings.json` і в `BookingOptions` дорівнює 3, а не 5. Користувач із 4 бронюваннями вже понад ліміт, тож обидва запити отримають `422`. Окремо: підрахунок і вставка не атомарні, тому й за ліміту 5 паралельні запити могли б обидва отримати `201`.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** після двох одночасних запитів рівно 5 активних confirmed-бронювань.
- **Фактично:** ліміт у `appsettings.json` і в `BookingOptions` дорівнює 3, а не 5. Обидва запити буде відхилено, лишиться 4 документи. За ліміту 5 неатомарна перевірка могла б дати 6. Для підрахунку в БД, за кодом, використовувати `OwnerId`, `Status`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`
- **Очікувано:** D1 (4 активні) → `201`; D2 (5 активних) → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у `appsettings.json` і в `BookingOptions` дорівнює 3, а не 5. D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 за кодом відповідає очікуванню, підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe`
- **Очікувано:** D1 (бронювання триває) → `422 ACTIVE_BOOKING_LIMIT`; D2 (завершилося) → `201`.
- **Фактично:** ліміт у `appsettings.json` і в `BookingOptions` дорівнює 3, а не 5. У D2 після завершення одного бронювання лишається 4 активні, тож замість `201` буде `422`. Саме правило «враховується до `EndAt`» реалізовано правильно; D1 відповідає очікуванню, підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` @ `80200fe`
- **Очікувано:** D1 (невідоме поле `foo` і відсутня кімната) → `400 INVALID_REQUEST`; D2–D10 — коди за порядком перевірок.
- **Фактично:** проблемний набір — D1. Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). Для D2–D10 порядок у коді відповідає очікуванню (кімната → активність → назва → опис → учасники → інтервал → години → вікно → ліміт → перетин); підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`
- **Очікувано:** після вибору «Рубін» під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем виводиться чип із назвою кімнати й текст «· місткість: 4 осіб»: з малої літери та з крапкою-розділювачем попереду. Значення місткості правильне, текст не збігається дослівно.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe`
- **Очікувано:** додаткове поле `foo` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). В runtime: перевірити наявність `code` у середовищі, де виконується TC, і зафіксувати значення `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe`
- **Очікувано:** `title` = `{"text": "Planning"}` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). В runtime: перевірити наявність `code` у середовищі, де виконується TC, і зафіксувати значення `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe`
- **Очікувано:** `attendeeCount` = `4.5` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). В runtime: перевірити наявність `code` у середовищі, де виконується TC, і зафіксувати значення `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe`
- **Очікувано:** додаткове поле `id` → `400`, `code` = `"INVALID_REQUEST"`.
- **Фактично:** Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). В runtime: перевірити наявність `code` у середовищі, де виконується TC, і зафіксувати значення `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21,26-30` @ `80200fe`
- **Очікувано:** D1 (`title` = `{"$ne": null}`) і D2 (ключ `$set`) → `400 INVALID_REQUEST`.
- **Фактично:** Поле відхиляє десеріалізатор ще до виклику обробника. Код `INVALID_REQUEST` у тіло записує лише `JsonRequestExceptionHandler`, тобто коли фреймворк кидає `BadHttpRequestException`. За замовчуванням ASP.NET Core робить це тільки в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`), а в `Program.cs` опцію явно не задано. Поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. TC середовища не задає, тому розбіжність можлива (правило 11). Стосується обох наборів. В runtime: перевірити наявність `code` у середовищі, де виконується TC, і зафіксувати значення `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** D1 (`title` = `123`), D2 (`attendeeCount` = `"4"`), D3 (`title` = `["Planning"]`) → не `2xx`.
- **Фактично:** проблемний набір — D2. `AttendeeCount` має тип `int?`, а JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків (`AllowReadingFromString`). `Program.cs` змінює лише обробку невідомих полів, `NumberHandling` не обмежує. Рядок `"4"` стане числом 4, і запит отримає `201`. D1 і D3 десеріалізатор відхиляє; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** для D1–D3 кількість документів у `bookings` лишається N.
- **Фактично:** проблемний набір — D2. `AttendeeCount` має тип `int?`, а JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків (`AllowReadingFromString`). `Program.cs` змінює лише обробку невідомих полів, `NumberHandling` не обмежує. Рядок `"4"` стане числом 4, і документ буде створено (N+1). D1 і D3 до запису не доходять; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49,98-108` @ `80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** запис створюється, але без причини. Помилка назви має `FieldErrors`, тому спрацьовує гілка з текстом `booking create failed owner=… fields=1`: ні коду, ні назви поля в ній немає. Друга гілка пише `Message`, теж не `Code`. Маркер `⚠ неузгоджено` лишається.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** підказка «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».
- **Фактично:** у коді жорстко задано «до 3 активних броней». Решта тексту збігається. Показ підказки підтвердити в runtime.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` @ `80200fe` — відсутній `roomId` і рядок, який не проходить `Guid.TryParse`, дають `INVALID_REQUEST`; сервіс повертає 400.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 (без `roomId`) і D2 (`"not-a-uuid"`) отримують не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — в обох наборах вихід до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` — `Description` nullable, відсутній ключ нормалізується в `null` без помилки.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без ключа `description` отримує `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` @ `80200fe` — відсутнє `attendeeCount` (null) дає помилку поля, `ValidateStructure` повертає `INVALID_REQUEST`, а сервіс — статус 400 (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe`).
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без ключа `attendeeCount` отримує не `2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за структурної помилки метод завершується до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без ключа `attendeeCount` кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` @ `80200fe` — відсутнє `date` (null) дає помилку поля, `ValidateStructure` повертає `INVALID_REQUEST`, а сервіс — статус 400 (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe`).
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без ключа `date` отримує не `2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за структурної помилки метод завершується до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без ключа `date` кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` @ `80200fe` — відсутнє `startTime` (null) дає помилку поля, `ValidateStructure` повертає `INVALID_REQUEST`, а сервіс — статус 400 (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe`).
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без ключа `startTime` отримує не `2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за структурної помилки метод завершується до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без ключа `startTime` кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` @ `80200fe` — відсутнє `endTime` (null) дає помилку поля, `ValidateStructure` повертає `INVALID_REQUEST`, а сервіс — статус 400 (`backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe`).
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без ключа `endTime` отримує не `2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за структурної помилки метод завершується до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без ключа `endTime` кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` — `Results.Created` ставить `Location` з `booking.Id`; `BookingResponse` має всі 16 полів і не має `_id`; поля скасування — `null`; відповідь будується з того самого `BookingDocument`, який передано в `InsertAsync`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера. Збіг із документом потребує читання з БД.
- **Перевірити в runtime:** `201`; `Location` = `/api/bookings/{id}` з `id` тіла; усі 16 полів присутні, `_id` немає (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1); поля скасування `null` (REQ-6.4.2); 13 значень збігаються з документом (REQ-6.6). Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена. **Ризик поза умовами TC:** `createdAt`/`updatedAt` у відповіді мають точність .NET (100 нс), а BSON Date зберігає мілісекунди. За рівного `08:00:00Z` значення збігаються, але за реального годинника з дробовими частками мілісекунди відповідь відрізнятиметься від документа; помітно за 7 знаками після секунд у відповіді.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — офісний час конвертується з `Europe/Warsaw` в UTC, у відповіді тип часу позначено як `Utc`, тож серіалізується із суфіксом `Z`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `201`; `startAt` і `endAt` відповідають `2030-11-05T09:00:00Z` і `2030-11-05T10:00:00Z` та мають суфікс `Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` @ `80200fe` — тіло будується лише з новоствореного документа; дані інших бронювань у відповідь не потрапляють.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` та `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` — ендпоінт має `RequireAuthorization()`, а перенаправлення cookie-схеми замінено на `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без сесії отримує `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — `/bookings` загорнуто в `RequireAuth`; без користувача виконується `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії веде на `/sign-in`.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — власник береться з claim `NameIdentifier`; політик чи ролей ендпоінт не вимагає.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `201`; `ownerId` дорівнює ідентифікатору користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — `GET /api/rooms` фільтрує за `IsActive`, форма показує всі отримані кімнати. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** D1: «Сапфір» є у списку; D2: «Опал» відсутній.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` — сервер заново читає кімнату з БД під час створення, `IsActive = false` дає `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** після деактивації за відкритої форми `POST /api/bookings` повертає `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fe` — ненайдена кімната дає `ROOM_NOT_FOUND` зі статусом 404.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `404`, `code` = `"ROOM_NOT_FOUND"`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — неактивна кімната дає `ROOM_INACTIVE` зі статусом 422.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `422`, `code` = `"ROOM_INACTIVE"`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — застосовано лише `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома внутрішніми пробілами.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fe` — у документ записується значення після `Trim()`, внутрішні пробіли збережено.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` @ `80200fe` — помилка лише за довжини понад `TitleMaxLength` = 100 (`backend/Neovercity.RoomBooking.Api/appsettings.json` @ `80200fe`). Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 (100 символів) → `201`; D2 (101) → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` — `null`, відсутній ключ, порожній рядок і самі пробіли дають `TITLE_REQUIRED`; `ValidateStructure` `title` не перевіряє, тож 400 не виникає.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-33` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — порожня назва або самі пробіли дають локальну помилку, `createBooking` не викликається; серверна перевірка дублює правило.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` @ `80200fe` — довжина рахується після `Trim()`, помилка лише понад 1000.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 → `201`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — `null`, порожній рядок і самі пробіли нормалізуються в `null`.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** для D1–D3 `201`, `description` документа = `null`. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — текст опису лише обрізається по краях; HTML і Markdown не перетворюються.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 і D2 → `201`, `description` у розібраному JSON збігається з надісланим.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fe` — у документ іде той самий рядок без перетворень.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** D1 і D2: `description` документа збігається з надісланим. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — значення менше 1 дає `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `422`, `code` = `"ATTENDEE_COUNT_OUT_OF_RANGE"`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` — значення понад місткість дає `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `attendeeCount` = 9 за місткості 8 → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` — форма перевіряє раніше завантажену місткість 8 і пропускає 6, сервер читає кімнату заново й порівнює з 4.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** після зменшення місткості до 4 `POST /api/bookings` повертає `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — межі включні: помилки лише за значень, менших за 1 або більших за місткість.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 (1) і D2 (8) → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — тривалість рахується в межах однієї дати; від'ємна дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `11:00`–`10:00` → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — конвертація через `TimeZoneInfo` враховує літній час.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83,94` @ `80200fe` — у документ записуються ті самі UTC-значення.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — строгий розбір `yyyy-MM-dd` і `HH:mm`; усі шість значень його не проходять. Помилку формує сам сервіс, тож `code` є в будь-якому середовищі.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — форма надсилає дату й час рядками без конвертації в пояс пристрою, у UTC їх переводить сервер за `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** за поясу `America/New_York` у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` — початок або кінець, не кратний 15 хв, дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `10:00`–`10:00` → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json` @ `80200fe` — межі 30 і 240 включні.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 (30 хв) і D3 (240 хв) → `201`; D2 (15 хв) і D4 (255 хв) → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242` @ `80200fe` — помилка лише за початку раніше відкриття, `09:00` дозволено.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `09:00`–`10:00` → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242` @ `80200fe` — помилка лише за кінця пізніше закриття, `18:00` дозволено.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `17:00`–`18:00` → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` — `startMin >= close` та `endMin > close` дають `OUTSIDE_OFFICE_HOURS`; перевірку інтервалу 30 хв проходить.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `18:00`–`18:30` → `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя відхиляються, для буднів перевіряються години 09:00–18:00.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3 і D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` — відхиляється лише `startAt` раніше ніж now + 30 хв.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`. Серверний час береться з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` @ `80200fe`), перемикача в застосунку немає — задавати його доведеться на рівні середовища. **Ризик поза умовами TC:** порівняння враховує частки секунди. Якщо годинник не зафіксовано рівно на `08:00:00.000`, D1 отримає `422 OUTSIDE_BOOKING_WINDOW`; тоді звірити фактичний час сервера в момент запиту.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` — остання дозволена дата = офісна дата моменту now + 30 діб; для D3 це 2030-12-06.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 і D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`. Серверний час береться з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` @ `80200fe`), перемикача в застосунку немає — задавати його доведеться на рівні середовища. **Ризик поза умовами TC:** доби додаються в UTC, а не до офісної дати. Якщо в межах 30 днів переводиться годинник, біля опівночі межа зсувається на день: за `2030-10-01T22:30:00Z` (00:30 2 жовтня у Варшаві) 30-й день, 1 листопада, буде відхилено. У датах TC переведення годинника немає.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно перевіряє лише сервер за своїм годинником; форма його не рахує й запит не блокує.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** за годинника пристрою `07:00Z` і сервера `08:00Z` запит на `09:15` → `422 OUTSIDE_BOOKING_WINDOW`. Серверний час береться з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` @ `80200fe`), перемикача в застосунку немає — задавати його доведеться на рівні середовища.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` — помилка вікна повертається до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні. Серверний час береться з `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13` @ `80200fe`), перемикача в застосунку немає — задавати його доведеться на рівні середовища.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — строгі порівняння `StartAt` з новим `endAt` і `EndAt` з новим `startAt`, суміжні інтервали не перетинаються.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 (`11:00`–`12:00`) і D2 (`09:00`–`10:00`) → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — перетин шукається лише за тим самим `RoomId`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — перетин шукається без урахування власника й дає `ROOM_UNAVAILABLE` зі статусом 409; одне активне бронювання в D2 менше за ліміт.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-43` @ `80200fe` — рахуються лише бронювання з `OwnerId` поточного користувача.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** користувач A без активних бронювань отримує `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fe` — серверний `Guid`, власник із сесії, `Europe/Warsaw`, `Confirmed`, версія 1, одна мітка для `CreatedAt` і `UpdatedAt`, `CancelledAt = null`, часові поля типу `DateTime`, одна вставка.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість стає N+1 (REQ-19.12); `id` — UUID і дорівнює `id` відповіді; `ownerId` = A (REQ-19.2.1); `timeZone`, `status`, `version`, `cancelledAt` відповідають REQ-19.5.1, REQ-19.6.1, REQ-19.7.1, REQ-19.9.1; `createdAt` = `updatedAt` (REQ-19.8.1); часові поля мають тип BSON Date (REQ-19.10.1). Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72` @ `80200fe` — обидві відмови повертаються до `InsertAsync` (рядок 94).
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість документів лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,203-242` @ `80200fe` — усі три випадки ловить клієнтська валідація, `FieldError` виводиться під відповідним полем. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі», D2 — біля «Опис», D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — авторизація виконується в middleware до розбору тіла.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит без сесії з полем `foo` отримує `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — тіло `409` складається з фіксованих рядків, даних знайденого бронювання в ньому немає.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136,283-292` @ `80200fe` — відповідь має `code`, `message`, `fieldErrors`; для порожньої назви заповнено `fieldErrors.title`.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** `422`; тіло містить `code` = `"TITLE_REQUIRED"`, `message` і `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47,85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79,133-134` @ `80200fe` — клік ставить `formOpen = true`, модалка має заголовок «Нове бронювання».
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** клік по кнопці відкриває форму «Нове бронювання». Для пошуку кнопки врахувати: у коді напис починається з повноширинного «＋» (U+FF0B), а не звичайного «+».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fe` — після успіху `onCreated` закриває форму й показує «Бронювання створено ✓».
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** після `201` форма закрита, показано підтвердження (REQ-22.2.1). Повідомлення зникає через 3,2 с.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36,51-83` @ `80200fe` — нове бронювання додається на початок списку в стані сторінки. Запиту списку з сервера в цій ревізії немає: він належить до пізніших задач, а TC передбачає середовище з `RB-16`.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** у середовищі з імплементованою `RB-16` нове бронювання з'являється в «Мої бронювання» без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` + `frontend/src/features/bookings/createValidation.ts:81-93` @ `80200fe` — після помилки змінюються лише банер і помилки полів; значення скидаються тільки під час відкриття форми.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** після `409 ROOM_UNAVAILABLE` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fe` — `disabled` залежить від `pending`, який діє від надсилання до відповіді. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** за затримки 5 с кнопка вимкнена до отримання відповіді. Напис на цей час змінюється на «Бронюю…», тож шукати кнопку слід не лише за текстом «Забронювати».

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — невідоме поле `foo` не проходить десеріалізацію, обробник і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — об'єкт у рядковому полі `title` не проходить десеріалізацію, обробник і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — дробове значення для `int?` не проходить десеріалізацію, обробник і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — невідоме поле `id` не проходить десеріалізацію, обробник і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66` @ `80200fe` — об'єкт у `title` (D1) або невідомий ключ `$set` (D2) не проходить десеріалізацію, обробник і `InsertAsync` не викликаються в жодному середовищі.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів у `bookings` лишається N. Підрахунок — `countDocuments` усієї колекції `bookings`, імена полів не потрібні.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — рядки лише обрізаються по краях і повертаються як звичайний текст.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** D1–D3 → `201`; значення поля в розібраному JSON збігається з надісланим.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` — значення записуються через типізований `InsertOneAsync` як рядки, не як оператори запиту.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** D1–D3: значення поля в документі збігається з надісланим. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83,94` @ `80200fe` — назва обрізається по краях, час переводиться в UTC.
- **Чому статичного аналізу недостатньо:** Фактичний запис (або його відсутність) у MongoDB читанням коду не підтверджується.
- **Перевірити в runtime:** `201`; у документі `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`. Поля в документі, за прочитаним кодом, збережені як `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `StartAt`, `EndAt`, `Status` тощо: camelCase-конвенцію не налаштовано, тож у запитах до БД потрібні ці імена.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` @ `80200fe` — дані прикладу проходять усі перевірки: 1 година до початку, вівторок, робочі години, 4 учасники з 8, 0 активних бронювань.
- **Чому статичного аналізу недостатньо:** HTTP-код і тіло відповіді формуються лише під час виконання запиту, зі станом БД та сервера.
- **Перевірити в runtime:** запит із прикладу тікета отримує `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — опція формується як назва · місткість «місць» з отриманих даних. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — є кнопки «Скасувати» та «Забронювати»; напис другої залежить від стану `pending`.
- **Чому статичного аналізу недостатньо:** Показ і стан елементів — результат рендеру та дій користувача в браузері.
- **Перевірити в runtime:** у відкритій формі видно кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — задано summary, схеми запиту й відповіді, коди 400, 401, 404, 409, 422 зі спільною `ApiErrorResponse`; вимогу cookie-автентифікації додає трансформер операцій. Scalar підключено лише в `Development`.
- **Чому статичного аналізу недостатньо:** Показ у Scalar — рендер зі згенерованої специфікації.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно summary, обидві схеми, вимогу автентифікації та всі п'ять кодів помилок зі схемою `{code, message, fieldErrors}`.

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
