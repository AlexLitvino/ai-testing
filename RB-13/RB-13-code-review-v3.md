# Create room booking — Code Review

Тікет: `RB-13`
Тест-кейси: `RB-13-test-cases-v6.md`
PR Summary: `RB-13-pr-summary-v10.md`
Код: `neoversity-ak/room-booking / PR #7 / 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`
Згенеровано: `2026-12-29`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270 @ 80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-38 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24 @ 80200fe` + `frontend/src/features/auth/RequireAuth.tsx:13-20 @ 80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35,54-66 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs @ 80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43 @ 80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22 @ 80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168 @ 80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe` + `frontend/src/features/bookings/officeFormat.ts:30-32 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245 @ 80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` + `frontend/src/features/bookings/createValidation.ts:18-58 @ 80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:54 @ 80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94 @ 80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72 @ 80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:25-45 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241 @ 80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128 @ 80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:66-71 @ 80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:70 @ 80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47,85-89 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:133-134 @ 80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-114 @ 80200fe` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95 @ 80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36,57-82 @ 80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129 @ 80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:100-129,142-149 @ 80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80 @ 80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108 @ 80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83 @ 80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:10-141 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212 @ 80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230 @ 80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274 @ 80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:137-151 @ 80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | RUNTIME | [API] | `frontend/src/features/bookings/api.ts:39-41 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки — літерал у розмітці («Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней»). Форма не отримує конфіг: `features/bookings/api.ts` має лише `GET /api/rooms` і `POST /api/bookings`. Після зміни конфігу лишаться «09:00–18:00» і «30–240 хв».

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** набори D1–D5: запит із `ownerId` (рядок, число, `null`, об’єкт, масив) → `201`.
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` (на класі та глобально в `Program.cs:14-17`) відхиляє будь-яке невідоме поле незалежно від його значення. Усі п’ять наборів завершаться `400`, а не `201`.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** `ownerId` у відповіді дорівнює ідентифікатору користувача сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` (на класі та глобально в `Program.cs:14-17`) відхиляє будь-яке невідоме поле незалежно від його значення. Запит відхиляється з `400`, тож бронювання й поля `ownerId` у відповіді не буде. Сам власник у коді береться із сесії (`BookingFeatureExtensions.cs:54`).

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** код відповіді `201`; `ownerId` документа дорівнює ідентифікатору користувача сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` (на класі та глобально в `Program.cs:14-17`) відхиляє будь-яке невідоме поле незалежно від його значення. Запит відхиляється з `400` до виклику сервісу, документ не створюється. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального індексу (індекси в `BookingStore.cs:15-30` не унікальні). Якщо обидва запити пройдуть перевірку до першої вставки, обидва отримають `201`. Обмеження визнане в коментарі `BookingStore.cs:46`. Гонка залежить від таймінгу: у runtime потрібні повторні спроби, один успішний прогін дефект не спростовує.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на цей інтервал.
- **Фактично:** перевірка перетину та вставка не атомарні, унікального обмеження в БД немає, тому можливі два `Confirmed`-документи на той самий інтервал. Гонка залежить від таймінгу: у runtime потрібні повторні спроби. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`
- **Очікувано:** користувач має 4 активні бронювання; з двох одночасних запитів рівно один отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а перевірка — `activeCount >= ActiveBookingLimit`. За 4 активних бронювань обидва запити отримають `422`. Крім того, підрахунок і вставка не атомарні (`CreateBookingService.cs:53`, `:94`), тож навіть із лімітом 5 паралельні запити могли б його перевищити.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`
- **Очікувано:** після двох одночасних запитів у користувача A рівно 5 активних confirmed-бронювань.
- **Фактично:** `ActiveBookingLimit` = 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а перевірка — `activeCount >= ActiveBookingLimit`. Обидва запити відхиляються, у БД лишається 4 документи. Захисту від паралельного перевищення ліміту також немає: підрахунок і вставка не атомарні. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`
- **Очікувано:** D1: 4 активні бронювання → `201`; D2: 5 активних → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а перевірка — `activeCount >= ActiveBookingLimit`. Набір D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. Набір D2 коду відповідає.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe`
- **Очікувано:** D1: 5 активних, одне триває → `422 ACTIVE_BOOKING_LIMIT`; D2: одне з п’яти завершилося → `201`.
- **Фактично:** `ActiveBookingLimit` = 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а перевірка — `activeCount >= ActiveBookingLimit`. У наборі D2 лишається 4 активні бронювання, тож відповідь буде `422`, а не `201`. Умова `EndAt > nowUtc` правильно рахує бронювання до завершення; набір D1 коду відповідає.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe`
- **Очікувано:** під полем «Кімната» показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем рендериться `RoomChip` із назвою кімнати, а далі текст «· місткість: 4 осіб»: інший регістр першої літери, зайвий роздільник «·» і назва кімнати перед текстом. Значення місткості береться з обраної кімнати правильно.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** D1–D3: код відповіді не `2xx`.
- **Фактично:** набір D2 (`attendeeCount` = `"4"`): Minimal API використовує `JsonSerializerDefaults.Web`, де `NumberHandling` = `AllowReadingFromString`; ні `Program.cs`, ні `CreateBookingRequest` це не перевизначають. Рядок `"4"` читається як число 4, і запит отримує `201`. Набори D1 і D3 (число й масив у `title`) відхиляються десеріалізатором.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** D1–D3: кількість документів у `bookings` = N.
- **Фактично:** набір D2 (`attendeeCount` = `"4"`): рядок читається як число 4 через типовий `AllowReadingFromString`, запит доходить до `InsertAsync` (`CreateBookingService.cs:94`), і кількість стає N+1. У наборах D1 і D3 запит не доходить до сервісу.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108 @ 80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** помилка `TITLE_REQUIRED` має `fieldErrors`, тому виконується гілка `booking create failed owner={OwnerId} fields={Fields}`: у лог потрапляють власник і кількість полів, а `error.Code` не пишеться. Запис буде, але без причини відмови.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней»

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`
- **Очікувано:** «… · 30–240 хв · крок 15 хв · до 5 активних броней».
- **Фактично:** у розмітці жорстко задано «… · до 3 активних броней». Решта тексту збігається. Значення 3 узгоджене з `ActiveBookingLimit` = 3 у конфігу, який теж розходиться з лімітом 5 із тест-кейсів.

### RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270 @ 80200fe` — робочі години, тривалість, горизонт і ліміт беруться з `BookingOptions`; для D1–D4 гілки ведуть до очікуваних кодів.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Сервіс отримує `BookingOptions` через `IOptions`, а не `IOptionsMonitor`: значення читаються один раз, і без перезапуску зміна конфігу не застосується.
- **Перевірити в runtime:** D1–D4 повертають коди з колонки «Очікуваний результат». Після зміни конфігу перезапустити бекенд.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe` — для відсутнього та не-UUID `roomId` `ValidateStructure` повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D2: код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — помилка структури повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** D1 і D2: кількість документів = N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe` — `Description` nullable і без `required`; `null` проходить валідацію.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без `description` → `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe` — за відсутності `attendeeCount` `ValidateStructure` повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без `attendeeCount` отримує не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — помилка структури для `attendeeCount` повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe` — за відсутності `date` `ValidateStructure` повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без `date` отримує не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — помилка структури для `date` повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe` — за відсутності `startTime` `ValidateStructure` повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без `startTime` отримує не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — помилка структури для `startTime` повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe` — за відсутності `endTime` `ValidateStructure` повертає `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без `endTime` отримує не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — помилка структури для `endTime` повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-38 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe` — `Location` будується з `booking.Id`; `BookingResponse` має всі 16 полів, `_id` немає, поля скасування — `null`; відповідь створюється з того самого об’єкта, що вставляється в БД. Це охоплює REQ-6.2.1, REQ-6.2.2, REQ-6.4.1, REQ-6.4.2 і REQ-6.6.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Ризик для REQ-6.6: відповідь бере `CreatedAt`/`UpdatedAt` з пам’яті з точністю до 100 нс, а BSON Date зберігає мілісекунди. Якщо серверний час не зафіксовано на цілій мілісекунді, значення розійдуться в дробовій частині. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** `201`, `Location` = `/api/bookings/{id}`, склад полів і `null` за кроками 3–4; значення відповіді = значення документа (крок 5), окремо порівняти `createdAt` і `updatedAt`.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — час `Europe/Warsaw` конвертується в UTC, `DateTimeKind.Utc` серіалізується із суфіксом `Z`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` — відповідь будується лише зі щойно створеного документа; дані інших бронювань у неї не потрапляють.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` і `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` — ендпоінт має `RequireAuthorization()`, cookie-схема замість редиректу повертає `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без сесії → `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24 @ 80200fe` + `frontend/src/features/auth/RequireAuth.tsx:13-20 @ 80200fe` — маршрут `/bookings` загорнуто в `RequireAuth`; без користувача виконується `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії веде на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35,54-66 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs @ 80200fe` — політика вимагає лише автентифікації, без ролей; `ownerId` береться з claim `NameIdentifier` сесії.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `201`; `ownerId` = ідентифікатор користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` — `GET /api/rooms` фільтрує за `IsActive`; список форми рендериться з цієї відповіді.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** D1: «Сапфір» є у списку; D2: «Опал» відсутній.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43 @ 80200fe` — кімната щоразу повторно читається з БД; неактивна → `422 ROOM_INACTIVE`. Клієнт активність перед відправленням не перевіряє.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** після деактивації кімнати форма отримує `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22 @ 80200fe` — відсутня кімната → `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `404`, `code` = `"ROOM_NOT_FOUND"`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` — неактивна кімната → `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ROOM_INACTIVE"`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168 @ 80200fe` — `Trim()` прибирає лише крайні пробіли; внутрішні не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` — у документ записується обрізане значення зі збереженими внутрішніми пробілами.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` — після `Trim()` понад 100 символів → `TITLE_TOO_LONG`; рівно 100 проходить.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 (100) → `201`; D2 (101) → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` — `null`, відсутнє, порожнє та пробільне значення ведуть до `TITLE_REQUIRED`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` — порожня або пробільна назва дає клієнтську помилку, і `createBooking` не викликається; сервер має таку саму перевірку.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** D1 і D2: кількість документів = N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` — довжина рахується після `Trim()`; понад 1000 → `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D3 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` — порожній, пробільний і `null` опис нормалізується до `null`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1–D3: опис документа = `null`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` — текст не перетворюється, лише `Trim()`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D2: `201`; `description` після розбору JSON без змін.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` — у документ записується текст без перетворень.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1 і D2: опис документа без змін.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` — `AttendeeCount < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"ATTENDEE_COUNT_OUT_OF_RANGE"`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` — значення понад місткість → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"CAPACITY_EXCEEDED"`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` — місткість береться зі щойно прочитаної кімнати; форма порівнює з раніше завантаженою місткістю 8 і пропускає 6.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** після зменшення місткості до 4 → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` — межі включні: 1 і значення місткості проходять.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 (1) і D2 (8) → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` — обидва часи прив’язані до однієї дати; від’ємна тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — конвертація через `TimeZoneInfo` враховує літній час.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду і залежать від даних часових поясів на сервері. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` — у документ записуються UTC-значення з урахуванням літнього часу.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** у документі `2030-07-02T08:00:00Z` і `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` — строгий розбір `yyyy-MM-dd` і `HH:mm`; невдача → `400 INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe` + `frontend/src/features/bookings/officeFormat.ts:30-32 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` — форма надсилає дату й час рядками без конвертації в пояс пристрою; у UTC їх переводить сервер.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** за поясу `America/New_York` у документі `2030-11-06T09:00:00Z` і `2030-11-06T10:00:00Z`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` — некратність 15 хв початку або кінця → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` — нульова тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"INVALID_TIME_RANGE"`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` — межі 30 і 240 хв включні.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D3 → `201`; D2 і D4 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — відхиляється лише початок раніше за 09:00.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `09:00`–`10:00` → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — відхиляється лише кінець пізніше за 18:00.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `17:00`–`18:00` → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245 @ 80200fe` — початок о 18:00 → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`, `code` = `"OUTSIDE_OFFICE_HOURS"`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` — субота, неділя та час поза 09:00–18:00 → `OUTSIDE_OFFICE_HOURS`; п’ятниця й понеділок проходять.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D3 і D4 → `201`; D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe` — `startAt < now + 30 хв` → `OUTSIDE_BOOKING_WINDOW`; рівно 30 хв проходить.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище. Для D1 час має бути зафіксований точно на `08:00:00.000`: якщо годинник іде далі, відповідь буде `422`.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` — гранична дата рахується як офісна дата від `now + 30 днів`; 30-й день включно.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** D1 і D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` + `frontend/src/features/bookings/createValidation.ts:18-58 @ 80200fe` — вікно рахується за серверним `TimeProvider`; форма вікно за годинником пристрою не перевіряє.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** `422`, `code` = `"OUTSIDE_BOOKING_WINDOW"`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — помилка вікна повертається до `InsertAsync`; годинник пристрою у розрахунку не бере участі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — строгі нерівності (`StartAt` раніше за новий `endAt`, `EndAt` пізніше за новий `startAt`) не вважають суміжні інтервали перетином.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:54 @ 80200fe` — перетин шукається лише в межах того самого `RoomId`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит на кімнату Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe` — перетин із `Confirmed` шукається незалежно від власника → `409 ROOM_UNAVAILABLE`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe` — підрахунок фільтрує за `OwnerId`; бронювання користувача B не враховуються.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** користувач A → `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94 @ 80200fe` — `Id` — серверний GUID; `OwnerId` із сесії; `TimeZone`, `Status`, `Version`, `CancelledAt` задані, `CreatedAt` і `UpdatedAt` однакові; дати мають тип `DateTime`; виконується одна вставка. Це охоплює REQ-19.2.1, REQ-19.5.1, REQ-19.6.1, REQ-19.7.1, REQ-19.8.1, REQ-19.9.1, REQ-19.10.1 і REQ-19.12.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** N+1 документ; значення полів і типи BSON Date за кроками 3–6.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72 @ 80200fe` — обидві гілки відмови повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість = N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:25-45 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241 @ 80200fe` — клієнтська валідація створює помилки `title`, `description`, `attendeeCount`; кожна передається в `FieldError` свого поля.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** D1–D3: помилка біля «Назва зустрічі», «Опис» і «Учасників» відповідно.

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` — авторизація в middleware виконується до читання тіла запиту.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** запит без сесії з `foo` → `401`.

### RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128 @ 80200fe` — порядок викликів збігається з очікуваним, `code` береться від першої помилки (`code ??= errorCode`); усі гілки D1–D10 ведуть до очікуваних кодів.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Для D1: Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** D1–D10 повертають коди з колонки «Очікуваний результат».

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:66-71 @ 80200fe` — тіло `409` складається зі сталих текстів без даних знайденого бронювання.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає даних бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:70 @ 80200fe` — `ApiErrorResponse` має `Code`, `Message`, `FieldErrors`; для порожньої назви заповнені всі три.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** `422`; `code` = `"TITLE_REQUIRED"`, присутні `message` і `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47,85-89 @ 80200fe` + `frontend/src/features/bookings/CreateBookingModal.tsx:133-134 @ 80200fe` — клік встановлює `formOpen`, і рендериться модалка «Нове бронювання». Напис на кнопці починається з повноширинного «＋» (U+FF0B), а не «+» — врахувати в текстових локаторах.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** клік по кнопці відкриває форму «Нове бронювання».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-114 @ 80200fe` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95 @ 80200fe` — після успіху `onCreated` закриває форму і показує toast «Бронювання створено ✓» на 3,2 с. Це охоплює REQ-22.2.1.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження показано.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36,57-82 @ 80200fe` — після `201` бронювання додається на початок списку в стані сторінки.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується. Передумова TC — імплементована `RB-16`; у цій ревізії список живе лише в стані сторінки, а запиту на отримання бронювань немає.
- **Перевірити в runtime:** після імплементації `RB-16` нове бронювання з’являється без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129 @ 80200fe` — у гілці помилки `fields` не змінюються; скидання є лише під час відкриття форми.
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:100-129,142-149 @ 80200fe` — `setPending(true)` виконується до запиту, `setPending(false)` — у `finally`; кнопка має `disabled={pending || …}`. Під час запиту напис змінюється на «Бронюю…».
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді; шукати її не за текстом «Забронювати».

### RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` — невідоме поле відхиляється через `JsonUnmappedMemberHandling.Disallow`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** запит із `foo` → `400`, `code` = `"INVALID_REQUEST"`.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` — невідоме поле відхиляється через `JsonUnmappedMemberHandling.Disallow`. Обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** запит із `foo`: кількість документів = N.

### RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` — `Title` має тип `string`, об’єкт десеріалізатор відхиляє.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** запит із об’єктом у `title` → `400`, `code` = `"INVALID_REQUEST"`.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` — `Title` має тип `string`, об’єкт десеріалізатор відхиляє. Обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** запит із об’єктом у `title`: кількість документів = N.

### RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` — `AttendeeCount` має тип `int?`, дробове число десеріалізатор відхиляє.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** запит із `attendeeCount` = `4.5` → `400`, `code` = `"INVALID_REQUEST"`.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` — `AttendeeCount` має тип `int?`, дробове число десеріалізатор відхиляє. Обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** запит із `attendeeCount` = `4.5`: кількість документів = N.

### RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` — поля `id` у контракті немає, його відхиляє `JsonUnmappedMemberHandling.Disallow`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** запит із клієнтським `id` → `400`, `code` = `"INVALID_REQUEST"`.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` — поля `id` у контракті немає, його відхиляє `JsonUnmappedMemberHandling.Disallow`. Обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** запит із клієнтським `id`: кількість документів = N.

### RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-20 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-32 @ 80200fe` — об’єкт у `title` не відповідає типу `string`, а ключ `$set` — невідоме поле; обидва відхиляються.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Помилку читання JSON перетворює на `INVALID_REQUEST` лише `JsonRequestExceptionHandler`, а він отримує виняток тільки за `RouteHandlerOptions.ThrowOnBadRequest`; за замовчуванням це ввімкнено лише в `Development`, і `Program.cs` його не перевизначає. Поза `Development` очікується `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** D1 і D2 → `400`, `code` = `"INVALID_REQUEST"`.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-66 @ 80200fe` — об’єкт у `title` не відповідає типу `string`, а ключ `$set` — невідоме поле; обидва відхиляються. Обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту.
- **Перевірити в runtime:** D1 і D2: кількість документів = N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` — рядки не інтерпретуються й не перетворюються, крім `Trim()`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду.
- **Перевірити в runtime:** D1–D3: `201`; значення після розбору JSON без змін.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80 @ 80200fe` — у документ значення потрапляють як звичайні рядки через типізовану модель.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1–D3: значення в документі без змін.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83 @ 80200fe` — назва обрізається, час конвертується в UTC.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання запиту. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `RoomId`, `Title`, `StartAt`, `Status` тощо), бо camelCase-конвенції чи `BsonElement` у прочитаному коді немає; шукати їх треба саме так.
- **Перевірити в runtime:** `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:10-141 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe` — запит із прикладу проходить усі перевірки та доходить до `201`.
- **Чому статичного аналізу недостатньо:** код відповіді та тіло формуються під час виконання HTTP-запиту; статично доведено лише гілку коду. Код бере час із `TimeProvider.System`; засобу керувати серверним часом у прочитаному коді немає, його має забезпечити середовище.
- **Перевірити в runtime:** запит із прикладу → `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` — опція має формат «{назва} · {місткість} місць».
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується; текст залежить від даних `GET /api/rooms`.
- **Перевірити в runtime:** для кімнати «Рубін» місткістю 4 показано «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати»

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:137-151 @ 80200fe` — обидві кнопки є у footer; напис «Забронювати» умовний: під час запиту замінюється на «Бронюю…».
- **Чому статичного аналізу недостатньо:** видимий стан інтерфейсу — результат рендеру в браузері, за кодом не підтверджується.
- **Перевірити в runtime:** у відкритій формі видно «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` — задано summary, `Accepts`, `Produces` для `201`, `400`, `401`, `404`, `409`, `422`; усі помилки мають тип `ApiErrorResponse`; вимогу cookie-автентифікації додає transformer.
- **Чому статичного аналізу недостатньо:** документ генерується під час виконання, а `MapOpenApi` і Scalar підключаються лише в `Development`.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно всі перелічені елементи.

### RUNTIME: REQ-26.2 [API] — OpenAPI-специфікація містить операцію `POST /api/bookings`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` — операцію зареєстровано через `MapPost`, з OpenAPI її не виключено.
- **Чому статичного аналізу недостатньо:** документ генерується під час виконання, а `MapOpenApi` і Scalar підключаються лише в `Development`.
- **Перевірити в runtime:** специфікація містить `POST /api/bookings`.

### RUNTIME: REQ-26.3 [API] — Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації

- **Перевірено по коду:** `frontend/src/features/bookings/api.ts:39-41 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs @ 80200fe` — форма викликає `GET /api/rooms`; цей ендпоінт зареєстровано й не виключено з OpenAPI.
- **Чому статичного аналізу недостатньо:** документ генерується під час виконання, а `MapOpenApi` і Scalar підключаються лише в `Development`.
- **Перевірити в runtime:** специфікація містить `GET /api/rooms`.

## Підсумки тестування коду:

### Підсумок проходження

| Статус | Тест-кейси (TC-REQ) | Структурні (REQ) | Усього |
| --- | ---: | ---: | ---: |
| PASS | 0 | 3 | 3 |
| FAIL | 14 | 1 | 15 |
| RUNTIME | 81 | 5 | 86 |
| N/A | 0 | 0 | 0 |
| Blocker | 0 | 0 | 0 |
| Усього | 95 | 9 | 104 |

### Скільки йде в рантайм за поверхнею:

Cross-surface пункт рахується за кожною поверхнею окремо, тому «Усього» може перевищувати кількість пунктів.

| Поверхня | Кількість |
| --- | ---: |
| [UI] | 14 |
| [API] | 61 |
| [DB] | 25 |
| [Payment] | 0 |
| [Logs] | 1 |
| Усього | 101 |
