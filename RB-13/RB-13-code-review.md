# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2026-12-29`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-216, 237-242, 265 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:3-28 @ 80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95 @ 80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45, 74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx (маршрут /bookings) @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx (гілка !user) @ 80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54, 63-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs (LoginAsync, claim NameIdentifier) @ 80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs @ 80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191 @ 80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 35-43 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-114 @ 80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94 @ 80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23, 29-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:43 @ 80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:206, 214-218 @ 80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94 @ 80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:103-113 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218 @ 80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13 @ 80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62 @ 80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62 @ 80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62, 94 @ 80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62, 94 @ 80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-54 @ 80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39 @ 80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72, 94 @ 80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 203-242, 338-347 @ 80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41 @ 80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128, 290 @ 80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-198 @ 80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47, 85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 133-134 @ 80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36, 91-95 @ 80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-34, 57-82 @ 80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129, 43-75 @ 80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101, 128, 142-149 @ 80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5, 10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5, 10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94 @ 80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49, 99-108 @ 80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-94 @ 80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212 @ 80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230 @ 80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274 @ 80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149 @ 80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs (AddOperationTransformer, MapOpenApiDocumentation) @ 80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs (MapOpenApiDocumentation) @ 80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe`; `frontend/src/features/bookings/api.ts:39-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`.
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней» (крок 2).
- **Фактично:** підказка — статичний текст у JSX: «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не отримує значень секції `Booking`, тому зміна робочих годин і тривалості на тексті не позначиться.

### FAIL + RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45, 74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe`.
- **Очікувано:** крок 5 (REQ-6.6): `createdAt` і `updatedAt` у тілі `201` збігаються зі значеннями в документі `bookings`.
- **Фактично:** відповідь будується з об'єкта в пам'яті (`BookingResponse.From(booking)`), де `now` має точність до 100 нс, а BSON Date зберігає мілісекунди; значення не округлюється й документ не перечитується. Якщо серверний час має частки мілісекунди, `createdAt`/`updatedAt` у відповіді й документі відрізняються (за часу, замороженого рівно на `08:00:00Z`, розбіжність не проявиться). Решта очікувань коду відповідає й потребує лише runtime-підтвердження: `Location` з `id` (REQ-6.1.1), `id` без `_id` (REQ-6.2.1, REQ-6.2.2), усі 16 полів (REQ-6.4.1), `null` у полях скасування (REQ-6.4.2).

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs @ 80200fe`.
- **Очікувано:** `ownerId` будь-якого типу в тілі → `201`, а не `400 INVALID_REQUEST` (набори D1–D5).
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонені (`JsonUnmappedMemberHandling.Disallow` на класі й глобально в `Program.cs`). Десеріалізація падає, запит відхиляється з `400`. Проблемні всі набори D1–D5: виняток для `ownerId` не реалізовано.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`.
- **Очікувано:** запит із чужим `ownerId` створює бронювання, `ownerId` у відповіді = користувач A.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонені (`JsonUnmappedMemberHandling.Disallow` на класі й глобально в `Program.cs`). Десеріалізація падає, запит відхиляється з `400`. Відповіді `201` з `ownerId` не буде. Сам власник при створенні береться із сесії (`BookingFeatureExtensions.cs:54`).

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`.
- **Очікувано:** крок 1 → `201`; крок 2 → `ownerId` документа = користувач A.
- **Фактично:** `CreateBookingRequest` не має властивості `ownerId`, а невідомі поля заборонені (`JsonUnmappedMemberHandling.Disallow` на класі й глобально в `Program.cs`). Десеріалізація падає, запит відхиляється з `400`. Документ не створюється, тому крок 1 і крок 2 не виконуються.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62 @ 80200fe`.
- **Очікувано:** рівно один з одночасних запитів → `201`, інший → `409 ROOM_UNAVAILABLE`.
- **Фактично:** `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального індексу (`BookingStore.cs:15-30` створює лише неунікальні індекси; коментар у рядку 46 прямо це визнає). Обидва запити можуть пройти перевірку до вставки й обидва отримати `201`. Гарантії немає; у runtime перегони можуть проявлятися не щоразу, тож потрібна серія повторів.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30, 46-62 @ 80200fe`.
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на `12:00`–`13:00`.
- **Фактично:** `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального індексу (`BookingStore.cs:15-30` створює лише неунікальні індекси; коментар у рядку 46 прямо це визнає). Можливі два `Confirmed`-документи на той самий інтервал; потрібна серія повторів.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62, 94 @ 80200fe`.
- **Очікувано:** користувач із 4 активними бронюваннями: рівно один запит → `201`, інший → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт активних бронювань дорівнює 3 (`appsettings.json:25`, `BookingOptions.cs:23`), умова відмови — `activeCount >= ActiveBookingLimit`. За 4 активних обидва запити отримають `422`. Крім того, підрахунок і вставка не атомарні: навіть за ліміту 5 обидва запити могли б пройти.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62, 94 @ 80200fe`.
- **Очікувано:** після двох одночасних запитів у користувача рівно 5 активних бронювань.
- **Фактично:** ліміт активних бронювань дорівнює 3 (`appsettings.json:25`, `BookingOptions.cs:23`), умова відмови — `activeCount >= ActiveBookingLimit`. За 4 активних обидва запити відхиляються, лишається 4 документи. Після виправлення ліміту лишається ризик 6 документів через неатомарні підрахунок і вставку.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`.
- **Очікувано:** D1: 4 активних бронювання → `201`; D2: 5 активних → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт активних бронювань дорівнює 3 (`appsettings.json:25`, `BookingOptions.cs:23`), умова відмови — `activeCount >= ActiveBookingLimit`. Проблемний набір D1: 4 >= 3 → `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 коду відповідає, потребує runtime-підтвердження.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe`.
- **Очікувано:** D1: бронювання триває → `422 ACTIVE_BOOKING_LIMIT`; D2: одне з п'яти завершилося → `201`.
- **Фактично:** ліміт активних бронювань дорівнює 3 (`appsettings.json:25`, `BookingOptions.cs:23`), умова відмови — `activeCount >= ActiveBookingLimit`. Проблемний набір D2: лишаються 4 активних, 4 >= 3 → `422` замість `201`. Сама умова завершення (`EndAt > nowUtc`) коректна; D1 коду відповідає, потребує runtime-підтвердження.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-198 @ 80200fe`.
- **Очікувано:** після вибору «Рубін» під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем рендериться чип із назвою кімнати й текст «· місткість: 4 осіб», тобто «Рубін · місткість: 4 осіб». Число правильне, але текст відрізняється від очікуваного (мала літера, крапка-роздільник і назва кімнати попереду).

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`.
- **Очікувано:** D1–D3 → код відповіді не `2xx`.
- **Фактично:** `AttendeeCount` — `int?`, а Web-налаштування JSON в ASP.NET Core за замовчуванням дозволяють читати числа з рядків (`NumberHandling = AllowReadingFromString`); `Program.cs` змінює лише `UnmappedMemberHandling`. Проблемний набір D2: `"4"` прочитається як 4, і валідний запит отримає `201`. D1 (`title` = 123) і D3 (`title` — масив) не десеріалізуються в рядок; потребують runtime-підтвердження.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs (ConfigureHttpJsonOptions) @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`.
- **Очікувано:** D1–D3 → кількість документів = N.
- **Фактично:** `AttendeeCount` — `int?`, а Web-налаштування JSON в ASP.NET Core за замовчуванням дозволяють читати числа з рядків (`NumberHandling = AllowReadingFromString`); `Program.cs` змінює лише `UnmappedMemberHandling`. Проблемний набір D2: запит із `"4"` пройде валідацію і створить документ (N+1). D1 і D3 до вставки не доходять; потребують runtime-підтвердження.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49, 99-108 @ 80200fe`.
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED` (крок 2).
- **Фактично:** запис є, але без причини: для помилок із `fieldErrors` логується лише `booking create failed owner={OwnerId} fields={Fields}`, де `Fields` — кількість полів. `error.Code` не логується в жодній гілці. Маркер `⚠ неузгоджено` лишається.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`.
- **Очікувано:** підказка закінчується на «…крок 15 хв · до 5 активних броней».
- **Фактично:** у JSX жорстко задано «до 3 активних броней». Решта тексту збігається.

### RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-216, 237-242, 265 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:3-28 @ 80200fe` — робочі години, максимальна тривалість, горизонт і ліміт беруться з `BookingOptions`; усі чотири набори ведуть до очікуваних гілок.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. Опції читаються через `IOptions` (`CreateBookingService.cs:11,19`), значення якого кешується, тому застосування зміненого конфігу залежить від перезапуску сервісу.
- **Перевірити в runtime:** після зміни конфігу (з перезапуском) D1 → `422 OUTSIDE_OFFICE_HOURS`, D2 → `422 INVALID_TIME_RANGE`, D3 → `422 OUTSIDE_BOOKING_WINDOW`, D4 → `422 ACTIVE_BOOKING_LIMIT`.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — `ValidateStructure` додає помилку `roomId` і повертає `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 (без `roomId`) і D2 (`"not-a-uuid"`) → код відповіді не `2xx` (за кодом очікується `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` — вихід зі статусом 400 відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 (без `roomId`) і D2 (`"not-a-uuid"`) → кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95 @ 80200fe` — `Description` nullable, `null` нормалізується в `null` без помилки.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без ключа `description` → `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — `ValidateStructure` додає помилку `attendeeCount` і повертає `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без `attendeeCount` → код відповіді не `2xx` (за кодом очікується `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` — вихід зі статусом 400 відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** запит без `attendeeCount` → кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — `ValidateStructure` додає помилку `date` і повертає `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без `date` → код відповіді не `2xx` (за кодом очікується `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` — вихід зі статусом 400 відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** запит без `date` → кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — `ValidateStructure` додає помилку `startTime` і повертає `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без `startTime` → код відповіді не `2xx` (за кодом очікується `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` — вихід зі статусом 400 відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** запит без `startTime` → кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — `ValidateStructure` додає помилку `endTime` і повертає `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без `endTime` → код відповіді не `2xx` (за кодом очікується `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25, 94 @ 80200fe` — вихід зі статусом 400 відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** запит без `endTime` → кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — офісний час конвертується в UTC, у відповіді дати мають `DateTimeKind.Utc`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64, 95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` — відповідь містить лише поля нового документа; `HasOverlapAsync` повертає тільки `bool`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `201`; тіло не містить `id`, `title`, `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe` — ендпоінт має `RequireAuthorization()`, cookie-обробник замість редиректу віддає 401 `UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без автентифікації → `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx (маршрут /bookings) @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx (гілка !user) @ 80200fe` — `/bookings` загорнуто в `RequireAuth`, який без користувача рендерить `Navigate` на `/sign-in?from=…` (точні номери рядків не фіксувались, вказано блок).
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері.
- **Перевірити в runtime:** відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54, 63-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs (LoginAsync, claim NameIdentifier) @ 80200fe` — `ownerId` береться з claim сесії; перевірки ролей немає.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `201`; `ownerId` дорівнює ідентифікатору користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65, 187-191 @ 80200fe` — `GET /api/rooms` повертає лише кімнати з `IsActive`, форма рендерить саме цей список.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** D1: «Сапфір» є у списку; D2: неактивної «Опал» немає.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 35-43 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-114 @ 80200fe` — сервіс при кожному запиті заново читає кімнату з БД і перевіряє `IsActive`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** після деактивації кімнати надсилання форми → `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` — відсутня кімната → `ROOM_NOT_FOUND` зі статусом 404.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` — неактивна кімната → `ROOM_INACTIVE` зі статусом 422.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe` — застосовується лише `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома внутрішніми пробілами.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155, 168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79, 94 @ 80200fe` — у документ записується результат `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:26 @ 80200fe` — помилка виникає, коли довжина більша за `TitleMaxLength` = 100.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** D1 (100 символів) → `201`; D2 (101) → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe` — `null`/відсутній і порожній після `Trim()` `title` дають `TITLE_REQUIRED`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23, 29-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe` — клієнтська валідація зупиняє надсилання для порожньої й пробільної назви; сервер також відхиляє такий запит.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 і D2: після «Забронювати» кількість документів = N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:27 @ 80200fe` — довжина перевіряється після `Trim()` проти `DescriptionMaxLength` = 1000.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 → `201`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` — `null`, порожній і пробільний опис нормалізуються в `null`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** D1–D3: `201`, `description` документа = `null`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` — опис лише обрізається по краях, HTML/Markdown не обробляється.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 і D2: `201`, розпарсене значення `description` дорівнює надісланому (у сирому JSON кутові дужки можуть бути екрановані як `\u003C`/`\u003E`).

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80, 94 @ 80200fe` — у документ записується рядок без перетворення HTML/Markdown.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** D1 і D2: `description` документа дорівнює надісланому.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe` — значення менше 1 дає саме цей код.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `attendeeCount` = 0 → `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe` — значення понад місткість кімнати дає `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `attendeeCount` = 9 за місткості 8 → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27, 46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:43 @ 80200fe` — форма перевіряє раніше завантажену місткість 8 і пропускає запит, сервер бере актуальну місткість із БД.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** після зменшення місткості до 4 надсилання форми з 6 учасниками → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` — обидві межі не потрапляють у гілки помилок.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 (1) і D2 (8) → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:206, 214-218 @ 80200fe` — обидва часи прив'язані до однієї дати, від'ємна тривалість відхиляється.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `11:00`–`10:00` → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — конвертація йде через `TimeZoneInfo` для `Europe/Warsaw` з урахуванням літнього часу.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83, 94 @ 80200fe` — у документ записуються обчислені UTC-значення.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe` — строгий парсинг `yyyy-MM-dd` і `HH:mm` відхиляє всі шість наборів.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:103-113 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` — форма надсилає дату й час рядками без конвертації, пояс офісу застосовує сервер.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** за пояса пристрою `America/New_York` у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe` — час, не кратний `SlotStepMinutes` = 15, відхиляється.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218 @ 80200fe` — нульова тривалість відхиляється.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `10:00`–`10:00` → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23 @ 80200fe` — межі 30 і 240 включні.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 (30 хв) → `201`; D2 (15 хв) → `422 INVALID_TIME_RANGE`; D3 (240 хв) → `201`; D4 (255 хв) → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — початок у час відкриття не менший за `OfficeOpen`.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `09:00`–`10:00` → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — кінець, рівний `OfficeClose`, дозволений.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `17:00`–`18:00` → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe` — умова `startMin >= close` відхиляє початок о 18:00.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `18:00`–`18:30` → `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` — субота й неділя відхиляються, межі робочих годин перевіряються для кожного набору.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — відхиляється лише `startAt` раніше за now + 30 хв; рівність дозволена.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 (рівно 30 хв) → `201`; D2 (на 1 с менше) → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe` — гранична дата рахується від серверного часу + 30 днів у поясі офісу.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`; D3 → `201`.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — вікно рахується за `clock.GetUtcNow()` сервера; час пристрою в запит не потрапляє.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. Механізму керування серверним часом у переглянутому коді немає (зареєстровано `TimeProvider.System`), тож час слід задати засобами середовища.
- **Перевірити в runtime:** за годинника пристрою `07:00Z` і серверного `08:00Z` бронювання на 09:15 → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51, 94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13 @ 80200fe` — відмова за серверним часом повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після спроби кількість документів = N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — перетин визначається строгими порівняннями початку й кінця, які не вважають суміжні інтервали перетином.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — перетин шукається лише в тій самій кімнаті.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — перетин визначається без урахування власника; для D2 одне активне бронювання не вичерпує ліміт.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-54 @ 80200fe` — активні бронювання рахуються лише за `OwnerId` користувача сесії.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** за 5 бронювань користувача B запит користувача A → `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:5-39 @ 80200fe` — документ заповнюється всіма очікуваними значеннями, `Id` — `Guid.NewGuid()`, `CreatedAt` і `UpdatedAt` беруться з одного `stamp`, вставка одна.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** кількість = N+1 (REQ-19.12); `id` — UUID і дорівнює `id` відповіді; `ownerId` = A (REQ-19.2.1); `timeZone` = `Europe/Warsaw` (REQ-19.5.1); `status` = `Confirmed` (REQ-19.6.1); `version` = 1 (REQ-19.7.1); `createdAt` = `updatedAt` (REQ-19.8.1); `cancelledAt` = `null` (REQ-19.9.1); дати мають тип BSON Date (REQ-19.10.1).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51, 64-72, 94 @ 80200fe` — обидві відмови повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 (`422 TITLE_REQUIRED`) і D2 (`409 ROOM_UNAVAILABLE`): кількість документів = N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98, 203-242, 338-347 @ 80200fe` — клієнтська валідація заповнює `fieldErrors` для всіх трьох полів, кожне рендерить власний `FieldError`.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:36-41 @ 80200fe` — middleware авторизації виконується до прив'язки тіла в обробнику ендпоінта.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит без автентифікації з `foo` → `401`.

### RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128, 290 @ 80200fe` — порядок структура → кімната → `ROOM_INACTIVE` → поля → ліміт → перетин і порядок усередині полів збігаються з очікуваним; `code` фіксується за першою помилкою (`code ??=`).
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** D1–D10 повертають код і `code` з колонки «Очікуваний результат».

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62 @ 80200fe` — тіло складається зі сталих текстів, дані знайденого бронювання назовні не передаються.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає даних бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136 @ 80200fe` — `ApiErrorResponse` має рівно ці три поля, для порожньої назви всі заповнені.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** `422`; тіло містить `code` = `TITLE_REQUIRED`, `message`, `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47, 85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79, 133-134 @ 80200fe` — кнопка встановлює `formOpen`, модалка з відповідним заголовком рендериться.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері.
- **Перевірити в runtime:** натискання кнопки відкриває форму «Нове бронювання». Напис у коді — «＋ Нове бронювання» з повноширинним «＋» (U+FF0B), а не «+»: врахувати при пошуку кнопки.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36, 91-95 @ 80200fe` — `onCreated` закриває форму й показує toast.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері.
- **Перевірити в runtime:** після `201` форма закрита, показано підтвердження «Бронювання створено ✓» (REQ-22.2.1; зникає через 3200 мс).

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-34, 57-82 @ 80200fe` — створене бронювання додається на початок списку без перезавантаження.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Передумова TC — імплементований `RB-16`; у цій ревізії список живе лише у стані сторінки, `GET /api/bookings` немає (коментар у рядку 33).
- **Перевірити в runtime:** після `201` нове бронювання видно у «Мої бронювання» без перезавантаження; перевіряти після `RB-16`.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129, 43-75 @ 80200fe` — гілка помилки змінює лише помилки й банер; поля скидаються тільки під час відкриття форми.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері.
- **Перевірити в runtime:** після `409 ROOM_UNAVAILABLE` усі сім полів зберігають введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101, 128, 142-149 @ 80200fe` — `disabled` залежить від `pending`, який діє від надсилання до завершення запиту.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді. На час запиту її напис змінюється на «Бронюю…»: врахувати при пошуку.

### RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — невідоме поле заборонене (`Disallow`) і спричиняє помилку десеріалізації.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** поле `foo` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — невідоме поле заборонене (`Disallow`) і спричиняє помилку десеріалізації; до сервісу і `InsertAsync` запит не доходить.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** поле `foo` → кількість документів = N.

### RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — `Title` — рядок, JSON-об'єкт не десеріалізується.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** `title` як об'єкт → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — `Title` — рядок, JSON-об'єкт не десеріалізується; до сервісу і `InsertAsync` запит не доходить.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `title` як об'єкт → кількість документів = N.

### RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — `AttendeeCount` — `int?`, дробове число не десеріалізується.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** `attendeeCount` = 4.5 → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — `AttendeeCount` — `int?`, дробове число не десеріалізується; до сервісу і `InsertAsync` запит не доходить.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `attendeeCount` = 4.5 → кількість документів = N.

### RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — властивості `id` в запиті немає, невідомі поля заборонені.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** клієнтський `id` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — властивості `id` в запиті немає, невідомі поля заборонені; до сервісу і `InsertAsync` запит не доходить.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** клієнтський `id` → кількість документів = N.

### RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5, 10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — об'єкт у рядковому полі й невідомий ключ `$set` спричиняють помилку десеріалізації.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту. `code` для помилок десеріалізації формує `JsonRequestExceptionHandler`, а виняток для нього кидається за замовчуванням лише в `Development` (`ThrowOnBadRequest` у коді не задано); в іншому середовищі тіло `400` може бути без `INVALID_REQUEST`.
- **Перевірити в runtime:** D1 (`title` = `{"$ne": null}`) і D2 (`$set`) → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5, 10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs (TryHandleAsync) @ 80200fe` — об'єкт у рядковому полі й невідомий ключ `$set` спричиняють помилку десеріалізації; до сервісу і `InsertAsync` запит не доходить.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 (`title` = `{"$ne": null}`) і D2 (`$set`) → кількість документів = N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26 @ 80200fe` — рядки лише обрізаються по краях, вміст не інтерпретується.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** D1–D3: `201`, розпарсене значення поля дорівнює надісланому (у сирому JSON спецсимволи можуть бути екрановані).

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168, 182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80, 94 @ 80200fe` — значення записуються як рядкові поля типізованого документа.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** D1–D3: значення поля в документі дорівнює надісланому.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-94 @ 80200fe` — назва обрізається, час конвертується в UTC перед записом.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Імена полів у БД: `BsonElement`/camelCase-конвенції у прочитаних `Program.cs`, `MongoExtensions.cs` і класі документа немає, тож за замовчуванням драйвера поля зберігаються як `_id`, `OwnerId`, `Title`, `StartAt` тощо; шукати документ слід за цими іменами.
- **Перевірити в runtime:** `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe` — запит проходить усі перевірки: 60 хв, вівторок, старт за 60 хв від серверного часу, 0 активних бронювань.
- **Чому статичного аналізу недостатньо:** фактичні HTTP-код і тіло відповіді формуються лише під час виконання запиту.
- **Перевірити в runtime:** запит із прикладу тікета → `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` — опція формується з даних API за шаблоном «назва · місткість місць».
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Маркер `⚠ неузгоджено` лишається.
- **Перевірити в runtime:** опція має вигляд «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149 @ 80200fe` — обидві кнопки є у footer модалки.
- **Чому статичного аналізу недостатньо:** видимий стан екрана — результат рендеру й дій у браузері. Напис «Забронювати» умовний: під час запиту замість нього «Бронюю…».
- **Перевірити в runtime:** у відкритій формі видно кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs (AddOperationTransformer, MapOpenApiDocumentation) @ 80200fe` — в ендпоінті задекларовано summary, `Accepts`, `Produces` для 201 і п'яти кодів помилок з `ApiErrorResponse`; cookie-схема додається через `RequireAuthorization()`.
- **Чому статичного аналізу недостатньо:** сторінку Scalar і схеми генерує застосунок під час виконання, причому лише в `Development`.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно summary, схеми запиту й відповіді, вимогу автентифікації та коди 400, 401, 404, 409, 422 зі спільною схемою помилки.

### RUNTIME: REQ-26.2 [API] — OpenAPI-специфікація містить операцію `POST /api/bookings`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs (MapOpenApiDocumentation) @ 80200fe` — ендпоінт зареєстровано з OpenAPI-метаданими.
- **Чому статичного аналізу недостатньо:** документ OpenAPI генерується під час виконання, лише в `Development`.
- **Перевірити в runtime:** специфікація містить операцію `POST /api/bookings`.

### RUNTIME: REQ-26.3 [API] — Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe`; `frontend/src/features/bookings/api.ts:39-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` — форма завантажує кімнати з `GET /api/rooms`, ендпоінт зареєстровано з OpenAPI-метаданими.
- **Чому статичного аналізу недостатньо:** документ OpenAPI генерується під час виконання, лише в `Development`.
- **Перевірити в runtime:** специфікація містить `GET /api/rooms`.

## Підсумки тестування коду:

### Підсумок проходження

| Статус | Тест-кейси (TC-REQ) | Структурні (REQ) | Усього |
| --- | ---: | ---: | ---: |
| PASS | 0 | 3 | 3 |
| FAIL | 15 | 1 | 16 |
| RUNTIME | 80 | 5 | 85 |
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
