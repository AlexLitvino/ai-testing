# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11, 19 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12 @ 80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46 @ 80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46 @ 80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46 @ 80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46 @ 80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46 @ 80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37 @ 80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24 @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx:13-20 @ 80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191 @ 80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43 @ 80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94 @ 80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94 @ 80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59 @ 80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59 @ 80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43 @ 80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38 @ 80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72 @ 80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 203-241 @ 80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61 @ 80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47, 85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 133-134 @ 80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36, 91-95 @ 80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36, 57-82 @ 80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129 @ 80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101, 127-128, 142-149 @ 80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94 @ 80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108 @ 80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 82-83 @ 80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212 @ 80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-228 @ 80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274 @ 80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28 @ 80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149 @ 80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56, 61-72 @ 80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:68 @ 80200fe` — специфікація доступна лише в `Development` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:68 @ 80200fe` — специфікація доступна лише в `Development` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки — літерал у JSX «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Фронтенд не отримує значень секції `Booking` з бекенду, тому зміна конфігу підказку не змінює.
- **Перевірити в runtime:** прочитати підказку у формі після зміни конфігу.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11, 19 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12 @ 80200fe`
- **Очікувано:** після зміни параметра в конфігу запит одразу оцінюється за новим значенням: D1 — `422 OUTSIDE_OFFICE_HOURS`, D2 — `422 INVALID_TIME_RANGE`, D3 — `422 OUTSIDE_BOOKING_WINDOW`, D4 — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** параметри читаються через `IOptions` для `BookingOptions`, значення якого кешується на весь час роботи процесу. Кроку перезапуску TC не містить, тож працюючий сервер далі застосовує старі значення: D1 (09:00–10:00), D2 (180 хв) і D3 (15-й день) проходять валідацію й дають `201`. D4 збігається з очікуванням лише тому, що ліміт у коді вже дорівнює 3 (`appsettings.json:25`), а не через застосовану зміну. Самі значення не захардкоджені у валідації: після перезапуску гілки D1–D3 дають очікувані коди.
- **Перевірити в runtime:** виконати D1–D4 без перезапуску API, потім повторити з перезапуском і зафіксувати різницю.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** `201` для всіх наборів D1–D5 (`ownerId` ігнорується).
- **Фактично:** у `CreateBookingRequest` немає `OwnerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі й глобально). Десеріалізація падає на ключі `ownerId`, запит завершується `400` до виклику сервісу. Тип значення ролі не грає, тому суперечать очікуванню всі набори D1–D5.
- **Перевірити в runtime:** надіслати D1–D5 і зафіксувати код відповіді.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A).
- **Фактично:** у `CreateBookingRequest` немає `OwnerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі й глобально). Десеріалізація падає на ключі `ownerId`, запит завершується `400` до виклику сервісу. Тіла бронювання з `ownerId` у відповіді немає.
- **Перевірити в runtime:** надіслати запит із чужим `ownerId` і перевірити відповідь.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** `201`, документ створено з `ownerId` користувача сесії (A).
- **Фактично:** у `CreateBookingRequest` немає `OwnerId`, а невідомі поля заборонено (`JsonUnmappedMemberHandling.Disallow` на класі й глобально). Десеріалізація падає на ключі `ownerId`, запит завершується `400` до виклику сервісу. Документ не створюється.
- **Перевірити в runtime:** перевірити код відповіді й наявність документа в `bookings`.
- **Примітка:** Фактичні імена полів у БД: `_id`, `OwnerId`.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка `HasOverlapAsync` і вставка — окремі операції без транзакції, блокування чи унікального індексу (коментар у `BookingStore.cs:46` це визнає; індекс у рядках 17–23 не унікальний). Обидва запити можуть побачити вільний слот і обидва вставити документ. Тоді обидва отримають `201`.
- **Перевірити в runtime:** кілька разів надіслати пару одночасних запитів: розбіжність проявляється не щоразу.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94 @ 80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на 12:00–13:00.
- **Фактично:** перевірка `HasOverlapAsync` і вставка — окремі операції без транзакції, блокування чи унікального індексу (коментар у `BookingStore.cs:46` це визнає; індекс у рядках 17–23 не унікальний). Обидва запити можуть побачити вільний слот і обидва вставити документ. У колекції лишаться два документи.
- **Перевірити в runtime:** після кожної пари одночасних запитів рахувати документи.
- **Примітка:** Фактичні імена полів у БД: `RoomId`, `Status`, `StartAt`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`
- **Очікувано:** за 4 активних бронювань рівно один із двох одночасних запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3, а не 5: умова `activeCount >= 3` істинна вже за 4 бронювань, обидва запити отримують `422 ACTIVE_BOOKING_LIMIT`. Окремо: підрахунок і вставка не атомарні, тому й за ліміту 5 обидва запити могли б отримати `201`.
- **Перевірити в runtime:** надіслати пару одночасних запитів; після виправлення ліміту повторити кілька разів через гонку.
- **Примітка:** Передумову з 4–5 бронюваннями не можна створити через `POST /api/bookings` за ліміту 3; документи слід додати в БД напряму.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`
- **Очікувано:** після двох одночасних запитів у користувача A рівно 5 активних confirmed-бронювань.
- **Фактично:** за ліміту 3 обидва запити відхиляються, лишається 4 документи. Окремо: без атомарності за ліміту 5 могло б стати 6.
- **Перевірити в runtime:** порахувати активні документи користувача A після пари одночасних запитів.
- **Примітка:** Передумову з 4–5 бронюваннями не можна створити через `POST /api/bookings` за ліміту 3; документи слід додати в БД напряму. Фактичні імена полів у БД: `OwnerId`, `Status`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`
- **Очікувано:** D1 (4 активні) → `201`; D2 (5 активних) → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3 замість 5, тому D1 отримує `422 ACTIVE_BOOKING_LIMIT`. D2 за кодом відповідає очікуванню.
- **Перевірити в runtime:** D1 і D2: зафіксувати код відповіді.
- **Ризик поза умовами TC:** підрахунок і вставка не атомарні, паралельні запити одного власника можуть перевищити ліміт. У цьому TC запит один. Помітити: див. TC-REQ-18.1.1.1.
- **Примітка:** Передумову з 4–5 бронюваннями не можна створити через `POST /api/bookings` за ліміту 3; документи слід додати в БД напряму.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43 @ 80200fe`
- **Очікувано:** D1 (бронювання триває) → `422 ACTIVE_BOOKING_LIMIT`; D2 (одне з 5 завершилося) → `201`.
- **Фактично:** завершені бронювання коректно виключаються умовою `EndAt > nowUtc`, але в D2 лишається 4 активні, що не менше за ліміт 3, тож відповідь — `422 ACTIVE_BOOKING_LIMIT` замість `201`. D1 за кодом відповідає очікуванню.
- **Перевірити в runtime:** D1 і D2: зафіксувати код відповіді за відповідного серверного часу.
- **Примітка:** Передумову з 4–5 бронюваннями не можна створити через `POST /api/bookings` за ліміту 3; документи слід додати в БД напряму.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe`
- **Очікувано:** перша помилка за порядком перевірок для D1–D10; для D1 — `400 INVALID_REQUEST`.
- **Фактично:** розбіжність у D1: поле `foo` відхиляється під час десеріалізації. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`. Для D2–D10 порядок у коді відповідає очікуванню: кімната → `ROOM_INACTIVE` → title → description → attendeeCount → інтервал → робочі години → вікно → ліміт → перетин.
- **Перевірити в runtime:** D1 — перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`. D2–D10 — коди за набором.
- **Примітка:** 5 активних бронювань для D9 і D10 слід додати в БД напряму: ліміт у коді — 3.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe`
- **Очікувано:** під полем показано «Місткість: 4 осіб».
- **Фактично:** під полем рендериться мітка з назвою кімнати й текст з малої літери: «Рубін · місткість: 4 осіб». Значення місткості правильне, текст підказки відрізняється.
- **Перевірити в runtime:** вибрати «Рубін» і звірити фактичний текст підказки.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** невідоме поле `foo` відхиляється під час десеріалізації, статус `400` правильний. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** об'єкт у рядковому `title` відхиляється під час десеріалізації, статус `400` правильний. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** `4.5` не перетворюється на `int?`, десеріалізація падає, статус `400` правильний. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** поля `id` немає в контракті, десеріалізація його відхиляє, статус `400` правильний. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-29 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-20, 35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`
- **Очікувано:** D1 і D2 → `400 INVALID_REQUEST`.
- **Фактично:** об'єкт у `title` (D1) і невідомий ключ `$set` (D2) відхиляються під час десеріалізації, статус `400` правильний. Тіло `INVALID_REQUEST` пише лише `JsonRequestExceptionHandler`, якому потрібен викинутий виняток. Minimal API викидає його тільки за `RouteHandlerOptions.ThrowOnBadRequest`; застосунок цю опцію не задає, а типово вона ввімкнена лише в `Development`. TC середовища не задає: поза `Development` клієнт отримає `400` з порожнім тілом, без `code`.
- **Перевірити в runtime:** перевірити код і тіло відповіді на цільовому середовищі та зафіксувати його `ASPNETCORE_ENVIRONMENT`.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`
- **Очікувано:** не `2xx` для D1–D3.
- **Фактично:** D2: ASP.NET Core використовує типові веб-налаштування `System.Text.Json`, де `NumberHandling` = `AllowReadingFromString`; застосунок змінює лише `UnmappedMemberHandling`. Рядок `"4"` читається як число 4, запит проходить далі і повертає `201`. D1 (`123`) і D3 (масив) у рядковому `title` відхиляються з `400`, як очікується.
- **Перевірити в runtime:** D2: надіслати `attendeeCount` = `"4"`; D1, D3: підтвердити відмову.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`
- **Очікувано:** кількість документів = N для D1–D3.
- **Фактично:** D2: ASP.NET Core використовує типові веб-налаштування `System.Text.Json`, де `NumberHandling` = `AllowReadingFromString`; застосунок змінює лише `UnmappedMemberHandling`. Рядок `"4"` читається як число 4, запит проходить далі і створює документ (N+1). Для D1 і D3 запису немає.
- **Перевірити в runtime:** порахувати документи після кожного набору.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108 @ 80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилки з `FieldErrors` пишеться лише `booking create failed owner={OwnerId} fields={Fields}` — власник і кількість полів. Код `TITLE_REQUIRED` чи інша причина в лог не потрапляє. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** знайти запис за часом запиту й звірити його вміст.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:16-28 @ 80200fe`
- **Очікувано:** підказка «… · крок 15 хв · до 5 активних броней».
- **Фактично:** у розмітці жорстко задано «до 3 активних броней»; решта тексту збігається. Ліміт у конфігу також 3.
- **Перевірити в runtime:** прочитати підказку під полями форми.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46 @ 80200fe` — `ValidateStructure` для відсутнього `roomId` (D1) і `"not-a-uuid"` (D2) повертає `INVALID_REQUEST`; сервіс віддає `400`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D2 → код відповіді не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — структурна помилка повертається до виклику `InsertAsync` (`CreateBookingService.cs:94`), запису немає для D1 і D2.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N для D1 і D2.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe` — `Description` — nullable без вимоги наявності; `null` проходить валідацію.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без ключа `description` → `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46 @ 80200fe` — відсутній `attendeeCount` дає `INVALID_REQUEST`, сервіс віддає `400`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без ключа `attendeeCount` → код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `attendeeCount` завершує обробку до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46 @ 80200fe` — відсутній `date` дає `INVALID_REQUEST`, сервіс віддає `400`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без ключа `date` → код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `date` завершує обробку до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46 @ 80200fe` — відсутній `startTime` дає `INVALID_REQUEST`, сервіс віддає `400`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без ключа `startTime` → код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `startTime` завершує обробку до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46 @ 80200fe` — відсутній `endTime` дає `INVALID_REQUEST`, сервіс віддає `400`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без ключа `endTime` → код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41, 43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `endTime` завершує обробку до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37 @ 80200fe` — `Results.Created` задає `Location` = `/api/bookings/{booking.Id}` і тіло з тим самим `Id`. `BookingResponse` містить усі 16 полів (REQ-6.4.1), зокрема `id` (REQ-6.2.1), і не має `_id` (REQ-6.2.2); поля скасування створюються як `null` (`CreateBookingService.cs:89-91`, REQ-6.4.2). Відповідь будується з того самого об'єкта, який вставлено в БД (REQ-6.6).
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; `Location` збігається з `id` тіла; склад полів і `null`-значення за кроками 3–4; значення тіла збігаються з документом.
- **Ризик поза умовами TC:** відповідь бере `createdAt`/`updatedAt` з пам'яті з точністю .NET 100 нс, а BSON Date зберігає мілісекунди (`CreateBookingService.cs:45, 74, 87-88, 95`). За нефіксованого годинника з частками мілісекунди значення у відповіді й документі розійдуться (REQ-6.6). У TC час зафіксовано як `08:00:00.000`, тому розбіжність не проявляється. Помітити: порівняти дробову частину `createdAt` у тілі `201` і документі.
- **Примітка:** Фактичні імена полів у БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — локальний час `Europe/Warsaw` конвертується в UTC, у відповіді `DateTimeKind.Utc`, що серіалізується із суфіксом `Z`; для 2030-11-05 зсув +1 год.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` — тіло `201` складається лише з полів щойно створеного документа; дані інших бронювань у відповідь не потрапляють.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title`, `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` — ендпоінт має `RequireAuthorization()`; cookie-подія `OnRedirectToLogin` віддає `401` з `UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит без cookie сесії → `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24 @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx:13-20 @ 80200fe` — маршрут `/bookings` загорнуто в `RequireAuth`; без користувача рендериться `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe` — `ownerId` береться з claim `NameIdentifier` сесії; перевірки ролей на ендпоінті немає.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; `ownerId` дорівнює ідентифікатору користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191 @ 80200fe` — `GET /api/rooms` повертає кімнати з `IsActive`; список поля «Кімната» будується лише з цієї відповіді. D1 має потрапити в список, D2 — ні. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** «Сапфір» присутня (D1), «Опал» відсутня (D2).

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43 @ 80200fe` — сервер повторно читає кімнату з БД під час створення й перевіряє `IsActive`; форма не перезавантажує кімнати після відкриття (`CreateBookingModal.tsx:43-75`), тому запит буде надіслано.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** після деактивації кімнати натискання «Забронювати» → `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` — кімнату не знайдено → `ROOM_NOT_FOUND` зі статусом 404.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `404 ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` — `IsActive = false` → `ROOM_INACTIVE` зі статусом 422.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` — `Trim()` прибирає лише крайні пробіли, внутрішні не змінюються.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94 @ 80200fe` — у документ записується значення після `Trim()`, внутрішні пробіли збережено.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Примітка:** Фактичні імена полів у БД: `_id`, `Title`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` — межа `TitleMaxLength` = 100, порівняння строге (`>`): 100 символів проходять (D1), 101 дає `TITLE_TOO_LONG` (D2). Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` — `null` і відсутній ключ (D3, D4) та порожній після `Trim()` рядок (D1, D2) дають `TITLE_REQUIRED`; `ValidateStructure` поле `title` не перевіряє.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` — порожня (D1) або пробільна (D2) назва дає локальну помилку, `onSubmit` завершується до `createBooking`. На сервері той самий випадок відхиляє `BookingCreateValidation.cs:155-160`.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N для D1 і D2.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` — довжина рахується після `Trim()`, межа 1000, порівняння строге: D1 і D3 проходять, D2 дає `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D3 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe` — `""`, пробіли й `null` нормалізуються в `null`; атрибутів пропуску `null` у `BookingDocument.cs:16` немає.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** `201`; `description` документа = `null` для D1–D3.
- **Примітка:** Фактичні імена полів у БД: `_id`, `Description`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` — опис проходить лише `Trim()`, HTML і Markdown не перетворюються.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; значення `description` після розбору JSON дорівнює надісланому (D1, D2).

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` — у документ записується рядок після `Trim()` без перетворень.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** `description` документа дорівнює надісланому (D1, D2).
- **Примітка:** Фактичні імена полів у БД: `_id`, `Description`.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` — `AttendeeCount < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`, статус 422.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` — `AttendeeCount > roomCapacity` → `CAPACITY_EXCEEDED`, статус 422.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` — місткість береться з кімнати, прочитаної з БД під час запиту; клієнт звіряє 6 із раніше завантаженою місткістю 8 і пропускає запит.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** після зменшення місткості до 4 → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` — обидві межі включні: `1` і `8` за місткості 8 помилки не дають.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` — від'ємна тривалість → `INVALID_TIME_RANGE`; перенесення на наступну дату в коді немає.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — конвертація через `TimeZoneInfo` для `Europe/Warsaw`; для 2030-07-02 очікується зсув +2 год за даними часових поясів середовища.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94 @ 80200fe` — у документ записуються ті самі UTC-значення.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Примітка:** Фактичні імена полів у БД: `_id`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` — `TryParseExact` з форматами `yyyy-MM-dd` і `HH:mm` відхиляє всі набори D1–D6; відповідь `INVALID_REQUEST` формує сам застосунок, статус 400.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe` — форма надсилає введені рядки дати й часу без конвертації, у UTC їх переводить сервер за `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.
- **Примітка:** Фактичні імена полів у БД: `_id`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` — час, не кратний `SlotStepMinutes` = 15, → `INVALID_TIME_RANGE` для D1 і D2.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` — нульова тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` — межі 30 і 240 хв включні: D1 і D3 проходять, D2 (15 хв) і D4 (255 хв) дають `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1, D3 → `201`; D2, D4 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — `startMin < open` хибне для 09:00.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** 09:00–10:00 → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — `endMin > close` хибне для 18:00.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** 17:00–18:00 → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — 18:00–18:30 проходить перевірку інтервалу й дає `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` — субота й неділя (D1, D2) та час поза 09:00–18:00 (D5, D6) → `OUTSIDE_OFFICE_HOURS`; п'ятниця й понеділок (D3, D4) проходять.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe` — `startAt < now + 30 хв` — строга нерівність: рівно 30 хв (D1) проходить, 29 хв 59 с (D2) дає `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** порівняння враховує частки секунди. За годинника, що йде, запит D1 о `08:00:00.001Z` чи пізніше отримає `422 OUTSIDE_BOOKING_WINDOW`. TC фіксує `08:00:00.000`, тому розбіжність виключена. Помітити: D1 повертає `422` за незафіксованого серверного часу.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` — остання дозволена дата = офісна дата моменту `now + 30 днів`: D1 — `2030-12-05`, D2 перевищує її, D3 — `2030-12-06`, бо офісна дата вже 2030-11-06.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1, D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** 30 днів додаються до UTC-моменту, а не до офісної дати. За переведення годинника в межах діапазону дат біля півночі за Варшавою горизонт зсувається на день: восени о 00:00–00:59 стає 29 днів, навесні о 23:00–23:59 — 31. У датах TC переведення немає. Помітити: запит на 30-й і 31-й день у ці години перед переведенням.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — вікно рахується від серверного `TimeProvider`; клієнт вікно не перевіряє (`createValidation.ts:18-58`) і час пристрою не надсилає. 09:15 за Варшавою = `08:15Z`, раніше за `08:30Z`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — відмова за серверним часом повертається до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59 @ 80200fe` — умова перетину строга (початок наявного раніше за новий кінець, кінець наявного пізніше за новий початок), суміжні інтервали D1 і D2 не конфліктують.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59 @ 80200fe` — перетин шукається лише в межах того самого `RoomId`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** запит на кімнату Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe` — перетин із `Confirmed`-бронюванням тієї ж кімнати → `ROOM_UNAVAILABLE`, 409; власник бронювання не враховується (D1, D2). У D2 одне активне бронювання менше за ліміт.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.
- **Ризик поза умовами TC:** перевірка й вставка не атомарні, тож за паралельних запитів перетин може бути пропущено (`BookingStore.cs:46`). У цьому TC запит один. Помітити: див. TC-REQ-17.3.1.1.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44 @ 80200fe` — активні бронювання рахуються лише за `OwnerId` користувача сесії, бронювання B не враховуються.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** користувач A без активних бронювань → `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38 @ 80200fe` — `Id` = `Guid.NewGuid()`, той самий у відповіді; `OwnerId` із сесії (REQ-19.2.1); `TimeZone` = `Europe/Warsaw` (REQ-19.5.1); `Status` = `Confirmed` (REQ-19.6.1); `Version` = 1 (REQ-19.7.1); `CreatedAt` і `UpdatedAt` з однієї мітки (REQ-19.8.1); `CancelledAt` = `null` (REQ-19.9.1); часові поля мають тип `DateTime`, який драйвер пише як BSON Date (REQ-19.10.1); одна вставка на запит (REQ-19.12).
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** один новий документ (N+1) зі значеннями й типами за кроками 3–6.
- **Примітка:** Фактичні імена полів у БД: `_id`, `OwnerId`, `TimeZone`, `Status`, `Version`, `CancelledAt`, `StartAt`, `EndAt`, `CreatedAt`, `UpdatedAt`.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72 @ 80200fe` — обидві відмови (`TITLE_REQUIRED` у D1, `ROOM_UNAVAILABLE` у D2) повертаються до `InsertAsync` у рядку 94.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість документів = N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 203-241 @ 80200fe` — усі три набори ловить клієнтська валідація: помилка записується в `title` (D1), `description` (D2), `attendeeCount` (D3) і виводиться через `FieldError` під відповідним полем. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** помилка біля «Назва зустрічі» (D1), «Опис» (D2), «Учасників» (D3).
- **Ризик поза умовами TC:** серверні помилки `description`, `date`, `startTime`, `endTime` до полів не прив'язуються, показується банер із кодом (`createValidation.ts:80-93`). Набори TC до сервера не доходять. Помітити: відмова сервера за часом чи датою показує лише код у банері.

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe` — middleware авторизації виконується до прив'язки тіла запиту, тож невідоме поле не аналізується.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61 @ 80200fe` — з пошуку перетину повертається лише `bool`; тіло `409` містить сталі `code`, `message` і `fieldErrors.startTime`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає даних бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` — відповідь має `code`, `message`, `fieldErrors`; для порожнього `title` `fieldErrors` містить `title`.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `422`; `code` = `TITLE_REQUIRED`, присутні `message` і `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47, 85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 133-134 @ 80200fe` — натискання кнопки встановлює `formOpen`, модалка рендериться із заголовком «Нове бронювання».
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** натискання кнопки відкриває форму «Нове бронювання».
- **Примітка:** У написі кнопки використано повноширинний знак «＋» (U+FF0B), а не «+»; це важливо для пошуку кнопки за точним текстом.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36, 91-95 @ 80200fe` — після успіху `onCreated` закриває форму й показує toast «Бронювання створено ✓» (REQ-22.2.1), який зникає через 3,2 с.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження показано.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36, 57-82 @ 80200fe` — створене бронювання додається на початок списку в стані сторінки, без перезавантаження.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері. Передумова TC (`RB-16`) у цій ревізії не реалізована.
- **Перевірити в runtime:** після `201` нове бронювання присутнє у вигляді «Мої бронювання».
- **Примітка:** Запиту на отримання бронювань у ревізії немає (коментар у `BookingsPage.tsx:33`), список живе до перезавантаження сторінки. Перевірку слід виконувати на збірці з `RB-16`.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129 @ 80200fe` — гілка помилки змінює лише `fieldErrors`, банер і `pending`; `setFields` не викликається, форма не закривається.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** після `409` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101, 127-128, 142-149 @ 80200fe` — `pending` встановлюється перед запитом і знімається у `finally`; кнопка має `disabled={pending || rooms.length === 0}`. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді.
- **Примітка:** На час запиту напис кнопки змінюється на «Бронюю…».

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` — невідоме поле `foo` — помилка десеріалізації до виклику обробника, тому до `InsertAsync` виконання не доходить.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` — об'єкт у `title` — помилка десеріалізації до виклику обробника, тому до `InsertAsync` виконання не доходить.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` — дробове `attendeeCount` — помилка десеріалізації до виклику обробника, тому до `InsertAsync` виконання не доходить.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` — невідоме поле `id` — помилка десеріалізації до виклику обробника, тому до `InsertAsync` виконання не доходить.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` — об'єкт у `title` (D1) і невідомий ключ `$set` (D2) — помилка десеріалізації до виклику обробника, тому до `InsertAsync` виконання не доходить.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** кількість документів у `bookings` = N для D1 і D2.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` — рядки проходять лише `Trim()` і повертаються як текст.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`; значення поля після розбору JSON дорівнює надісланому (D1–D3).

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94 @ 80200fe` — значення записуються як рядкові поля типізованого документа; у запити до БД `title` і `description` не потрапляють.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** значення поля в документі дорівнює надісланому (D1–D3).
- **Примітка:** Фактичні імена полів у БД: `_id`, `Title`, `Description`.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 82-83 @ 80200fe` — `title` обрізається до `Planning meeting`, 10:00–11:00 за Варшавою 2030-11-05 дає 09:00Z–10:00Z.
- **Чому статичного аналізу недостатньо:** Фактичний стан колекції `bookings` після запиту залежить від виконання й доступу до MongoDB.
- **Перевірити в runtime:** у документі `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Примітка:** Фактичні імена полів у БД: `_id`, `Title`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe` — за даними прикладу жодна гілка відмови не спрацьовує: кімната активна, 4 ≤ 8, вівторок, 60 хв, старт через годину, активних бронювань 0.
- **Чому статичного аналізу недостатньо:** Код відповіді й тіло формуються під час виконання запиту (HTTP-конвеєр, MongoDB); читання коду фактичної відповіді не підтверджує.
- **Перевірити в runtime:** `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` — опція будується як `{room.name} · {room.capacity} місць`. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** опція «Рубін · 4 місць» присутня в полі «Кімната».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149 @ 80200fe` — «Скасувати» — сталий текст; напис другої кнопки залежить від стану: «Забронювати» без активного запиту, «Бронюю…» під час нього.
- **Чому статичного аналізу недостатньо:** Видимий стан інтерфейсу залежить від події, відповіді API та рендеру в браузері.
- **Перевірити в runtime:** у відкритій формі видно кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56, 61-72 @ 80200fe` — задано summary, схему запиту, схему `201`, статуси 400, 401, 404, 409, 422 зі схемою `ApiErrorResponse`; вимогу автентифікації додає operation transformer. Scalar підключається лише в `Development`.
- **Чому статичного аналізу недостатньо:** Scalar будує сторінку з генерованої специфікації; фактичний показ у браузері за кодом не доводиться.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` показано всі перелічені елементи.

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
