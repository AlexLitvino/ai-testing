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
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95 @ 80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95 @ 80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24 @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx:13-21 @ 80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:63-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:43-45 @ 80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-114 @ 80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25 @ 80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25 @ 80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-160 @ 80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27 @ 80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16 @ 80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:43-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:81 @ 80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe`; `frontend/src/features/bookings/officeFormat.ts:30-32 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:21 @ 80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:17-19 @ 80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:9 @ 80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:11 @ 80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245 @ 80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:13 @ 80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:15 @ 80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-113 @ 80200fe`; `frontend/src/features/bookings/officeFormat.ts:25-27 @ 80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:17 @ 80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:23-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:203-242 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:338-347 @ 80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:290 @ 80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:61 @ 80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:132-135 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:158 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71 @ 80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:134 @ 80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:91-95 @ 80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:20 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:34 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:57-82 @ 80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:115-129 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:43-75 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:81-93 @ 80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:127-129 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:142-149 @ 80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:101-107 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:158 @ 80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141 @ 80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212 @ 80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-228 @ 80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274 @ 80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:137-151 @ 80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:40-53 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-70 @ 80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe`; `frontend/src/features/bookings/api.ts:39-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`
- **Очікувано:** крок 2: після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** підказка — жорстко заданий текст «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней»; форма не читає конфіг, тож зміна робочих годин і тривалості на текст не вплине. «До 3» збігається з очікуванням лише випадково.

### FAIL + RUNTIME: REQ-6.6 [API] — Значення у відповіді `201` збігаються з документом *(у складі TC-REQ-6.1.1.1)*

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:87-88 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:33-34 @ 80200fe`
- **Очікувано:** крок 5: значення полів у тілі `201`, зокрема `createdAt` і `updatedAt`, збігаються з документом у `bookings`.
- **Фактично:** відповідь будується з об'єкта в пам'яті, де час має точність до 100 нс, а BSON Date зберігає мілісекунди. Тому `createdAt` і `updatedAt` у відповіді матимуть зайві дробові розряди порівняно з документом. Розбіжність не проявиться, лише якщо годинник показує цілі мілісекунди. Решта полів беруться з того самого об'єкта.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`
- **Очікувано:** D1–D5: запит з `ownerId` будь-якого типу → `201`.
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` заданий і на типі, і глобально; винятку для `ownerId` немає. Невідоме поле спричиняє `JsonException` → `400` для всіх наборів D1–D5 незалежно від типу значення.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`
- **Очікувано:** `ownerId` у відповіді = користувач сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` заданий і на типі, і глобально; винятку для `ownerId` немає. Невідоме поле спричиняє `JsonException` → `400`, тож відповіді з бронюванням і `ownerId` не буде. Чужий власник при цьому не підставляється.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`
- **Очікувано:** крок 1: `201`; крок 2: `ownerId` документа = користувач сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` заданий і на типі, і глобально; винятку для `ownerId` немає. Невідоме поле спричиняє `JsonException` → `400`, документ не створюється — крок 1 не виконується, перевіряти на кроці 2 нічого.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції чи блокування, а індекси `bookings` не унікальні. Обмеження визнано в коментарі `BookingStore.cs:46`. Якщо обидва запити пройдуть перевірку до першого запису, обидва отримають `201`. Прояв залежить від таймінгу.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62 @ 80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на 12:00–13:00.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції чи блокування, а індекси `bookings` не унікальні. Обмеження визнано в коментарі `BookingStore.cs:46`. За паралельного виконання можуть записатися два документи. Прояв залежить від таймінгу.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`
- **Очікувано:** за 4 активних бронювань рівно один запит отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3 і в `appsettings.json:25`, і за замовчуванням у `BookingOptions.cs:23`, а не 5: за 4 активних обидва запити отримають `422`. Крім того, підрахунок і вставка не атомарні, тож і з лімітом 5 обидва запити могли б пройти.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`
- **Очікувано:** після двох запитів — рівно 5 активних бронювань.
- **Фактично:** `ActiveBookingLimit` = 3 і в `appsettings.json:25`, і за замовчуванням у `BookingOptions.cs:23`, а не 5: обидва запити відхиляються, лишається 4 документи. З лімітом 5 неатомарні підрахунок і вставка допускали б 6.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`
- **Очікувано:** D1: 4 активних → `201`; D2: 5 активних → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** `ActiveBookingLimit` = 3 і в `appsettings.json:25`, і за замовчуванням у `BookingOptions.cs:23`, а не 5. D1: `4 >= 3` → `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 дає очікуваний `422`; його підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe`
- **Очікувано:** D1: бронювання триває → `422 ACTIVE_BOOKING_LIMIT`; D2: одне з п'яти завершилося → `201`.
- **Фактично:** `ActiveBookingLimit` = 3 і в `appsettings.json:25`, і за замовчуванням у `BookingOptions.cs:23`, а не 5. D2: лишається 4 активних, `4 >= 3` → `422` замість `201`. Сама умова `EndAt > now` коректна; D1 дає очікуваний `422`, його підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199 @ 80200fe`
- **Очікувано:** під полем показано «Місткість: 4 осіб».
- **Фактично:** текст у розмітці — «· місткість: 4 осіб»: з малої літери, з крапкою-роздільником, після назви кімнати. Число місткості підставляється правильно; розбіжність лише текстова.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`
- **Очікувано:** D1–D3: відповідь не `2xx`; зокрема D2 `attendeeCount` = `"4"`.
- **Фактично:** D2: `Program.cs:14-17` змінює лише `UnmappedMemberHandling`, а HTTP JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків (`AllowReadingFromString`). `"4"` стає `4`, і валідний запит отримає `201`. D1 (число) і D3 (масив) у `title` відхиляються як `JsonException`; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`
- **Очікувано:** D1–D3: кількість документів = N; зокрема D2 `attendeeCount` = `"4"`.
- **Фактично:** D2: `Program.cs:14-17` змінює лише `UnmappedMemberHandling`, а HTTP JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків (`AllowReadingFromString`). `"4"` стає `4`, і документ буде створено: N+1. D1 і D3 до запису не доходять; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:101-107 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:158 @ 80200fe`
- **Очікувано:** запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилок із `fieldErrors` пишеться лише `booking create failed owner={OwnerId} fields={Fields}`, тобто власник і кількість полів. Код `TITLE_REQUIRED` у журнал не потрапляє.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280 @ 80200fe`
- **Очікувано:** підказка закінчується «до 5 активних броней».
- **Фактично:** жорстко заданий текст закінчується «до 3 активних броней»; решта підказки збігається. Число узгоджене з лімітом 3 у коді (`appsettings.json:25`), але не з очікуванням.

### RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe` — D1–D4: межі беруться з `BookingOptions` (`OfficeOpen`/`OfficeClose`, `DurationMaxMinutes`, `HorizonDays`, `ActiveBookingLimit`), прив'язаних до секції `Booking`; гілки дають очікувані коди для кожного набору. Значення читаються через `IOptions`, тобто один раз на запуск застосунку.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після зміни конфігу й перезапуску backend: D1 → `422 OUTSIDE_OFFICE_HOURS`, D2 → `422 INVALID_TIME_RANGE`, D3 → `422 OUTSIDE_BOOKING_WINDOW`, D4 → `422 ACTIVE_BOOKING_LIMIT`.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — D1 (`roomId` відсутній) і D2 (`not-a-uuid`) не проходять `Guid.TryParse` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 і D2 — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — D1 і D2: гілка повертає `400` до виклику `InsertAsync` (рядок 94 — єдине місце запису).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 і D2 — кількість документів у `bookings` лишається N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95 @ 80200fe` — `Description` — nullable без вимоги наявності; `null` нормалізується в `null` без помилки, далі шлях до `201`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без ключа `description` → `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `attendeeCount` дає помилку поля `Required.` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без `attendeeCount` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — відсутній `attendeeCount`: гілка повертає `400` до виклику `InsertAsync` (рядок 94 — єдине місце запису).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту без `attendeeCount` кількість документів лишається N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `date` дає помилку поля `Required.` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без `date` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — відсутній `date`: гілка повертає `400` до виклику `InsertAsync` (рядок 94 — єдине місце запису).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту без `date` кількість документів лишається N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `startTime` дає помилку поля `Required.` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без `startTime` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — відсутній `startTime`: гілка повертає `400` до виклику `InsertAsync` (рядок 94 — єдине місце запису).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту без `startTime` кількість документів лишається N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — відсутній `endTime` дає помилку поля `Required.` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без `endTime` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — відсутній `endTime`: гілка повертає `400` до виклику `InsertAsync` (рядок 94 — єдине місце запису).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту без `endTime` кількість документів лишається N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:89-91 @ 80200fe` — `Location` = `/api/bookings/{id}` з тим самим `id`; модель має всі 16 полів, `_id` немає; поля скасування = `null`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** кроки 1–4: `201`, `Location`, склад полів (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1) і `null` у полях скасування (REQ-6.4.2). Крок 5 винесено в картку REQ-6.6.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — офісний час конвертується у UTC, `Kind` = `Utc`, що серіалізується із суфіксом `Z`; для листопада зсув +1 год дає 09:00Z і 10:00Z.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` — відповідь будується лише з нового документа; з перевірки перетину назовні виходить тільки `bool`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`, у тілі немає `id`, `title`, `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe` — ендпоінт має `RequireAuthorization()`, а cookie-подія замість редиректу ставить `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит без cookie сесії → `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24 @ 80200fe`; `frontend/src/features/auth/RequireAuth.tsx:13-21 @ 80200fe` — маршрут `/bookings` загорнуто в `RequireAuth`; без користувача повертається `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:63-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:43-45 @ 80200fe` — `ownerId` береться з claim `NameIdentifier` (= `user.Id` при вході); ролі не перевіряються.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`, `ownerId` у відповіді = ID користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:55-65 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe` — список форми заповнюється з `GET /api/rooms`, де фільтр `IsActive`; D1 потрапляє у вибірку, D2 — ні.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** D1 «Сапфір» є в списку, D2 «Опал» відсутня.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:103-114 @ 80200fe` — під час збереження сервер заново читає кімнату з БД і перевіряє `IsActive`; форма стан кімнати повторно не перевіряє й надсилає запит.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після деактивації надсилання форми → `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33 @ 80200fe` — кімнату не знайдено → `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43 @ 80200fe` — `IsActive` = `false` → `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25 @ 80200fe` — застосовується лише `Trim()`; внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`, `title` = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — у документ записується значення після `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25 @ 80200fe` — ліміт 100, умова `> maxLength`: D1 (100) проходить, D2 (101) → `TITLE_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` — D3/D4 (`null`) і D1/D2 (порожньо після `Trim()`) → `TITLE_REQUIRED`; структурна перевірка `title` не чіпає.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-160 @ 80200fe` — D1 і D2: `title.trim()` порожній → локальна помилка й `return` до виклику API; сервер має таке саме правило.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 і D2 — кількість документів лишається N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27 @ 80200fe` — довжина рахується після `Trim()`, ліміт 1000: D1 і D3 проходять, D2 → `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D3 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16 @ 80200fe` — D1–D3: порожній, пробільний і `null` опис нормалізуються в `null`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1–D3 → `201`, опис у документі = `null`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26 @ 80200fe` — D1, D2: опис проходить лише `Trim()`, без обробки HTML чи Markdown. Стандартний `System.Text.Json` екранує кутові дужки й лапки (`\u003C` тощо), тому порівнювати треба розпарсений JSON, а не сирий текст.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `201`, `description` після парсингу дорівнює надісланому.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — D1, D2: у документ іде рядок після `Trim()` без перетворень.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1, D2 — опис у документі дорівнює надісланому.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` — `0 < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe` — `9 > 8` → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:43-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:81 @ 80200fe` — форма звіряє 6 зі старою місткістю 8 і пропускає запит; сервер бере актуальну місткість 4 з БД.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після зменшення місткості надсилання форми → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124 @ 80200fe` — D1 (`1`) і D2 (`8` за місткості 8) не потрапляють у жодну гілку помилки.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219 @ 80200fe` — тривалість рахується в межах однієї дати: −60 хв ≤ 0 → `INVALID_TIME_RANGE`; перенесення на наступний день немає.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29 @ 80200fe` — конвертація через зону `Europe/Warsaw`; у липні зсув +2 год.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`, `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — у документ записуються ті самі UTC-значення.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** у документі 08:00Z і 09:00Z 2030-07-02.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25 @ 80200fe` — точний парсинг `yyyy-MM-dd` і `HH:mm`: D1–D6 не проходять → `INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113 @ 80200fe`; `frontend/src/features/bookings/officeFormat.ts:30-32 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83 @ 80200fe` — форма надсилає рядки дати й часу з полів без конвертації; пояс застосовує лише сервер.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** за поясу `America/New_York` документ має 09:00Z і 10:00Z 2030-11-06.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:21 @ 80200fe` — D1 (10:05) і D2 (11:10) не кратні 15 → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe` — тривалість 0 → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:17-19 @ 80200fe` — межі включні: D1 (30) і D3 (240) проходять, D2 (15) і D4 (255) → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D3 → `201`; D2, D4 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:9 @ 80200fe` — 09:00 не менше часу відкриття — помилки немає.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:11 @ 80200fe` — 18:00 не більше часу закриття — помилки немає.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245 @ 80200fe` — початок 18:00 ≥ закриття → `OUTSIDE_OFFICE_HOURS`; інтервал 30 хв коректний, тож цей код перший.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245 @ 80200fe` — D1, D2 — вихідні, D5, D6 — поза годинами → `OUTSIDE_OFFICE_HOURS`; D3 (п'ятниця) і D4 (понеділок) проходять.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:13 @ 80200fe` — умова `startAt < now + 30 хв`: D1 (рівно 30 хв) проходить, D2 (на 1 с менше) → `OUTSIDE_BOOKING_WINDOW`. Для D1 годинник має показувати рівно 08:00:00.000.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:15 @ 80200fe` — гранична дата = офісна дата `now + 30 днів`: D1 — 2030-12-05 включно, D2 — пізніше, D3 — після переходу за північ межа 2030-12-06.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-113 @ 80200fe`; `frontend/src/features/bookings/officeFormat.ts:25-27 @ 80200fe` — вікно рахується від серверного `clock`; годинник пристрою впливає лише на дату за замовчуванням у формі й у запит не йде.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422 OUTSIDE_BOOKING_WINDOW` попри відсталий годинник пристрою.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263 @ 80200fe` — відмова повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** кількість документів лишається N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — строгі нерівності `EndAt > startAt` і `StartAt` раніше за `endAt`: D1 (11:00–12:00) і D2 (09:00–10:00) не перетинаються з X.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — фільтр перетину містить `RoomId`, тому бронювання X в іншій кімнаті не враховується.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит на кімнату Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57 @ 80200fe` — D1 і D2: перетин 10:30–11:30 з X; власник у фільтрі не бере участі, тож чуже й власне бронювання конфліктують однаково.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44 @ 80200fe` — лічильник фільтрує за `OwnerId` поточного користувача; бронювання B не враховуються.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** користувач A з 0 активних → `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/appsettings.json:17 @ 80200fe` — `Id` — `Guid.NewGuid()`, повертається той самий; `OwnerId` із сесії; `TimeZone` = `Europe/Warsaw`, `Status` = `Confirmed`, `Version` = 1, `CancelledAt` = `null`; `CreatedAt` і `UpdatedAt` — одне значення; дати мають тип `DateTime`; вставка одна.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** N+1 документ; `id`, `ownerId`, `timeZone`, `status`, `version`, `cancelledAt`, рівність `createdAt`/`updatedAt` і тип BSON Date — за кроками 3–6.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — D1 (`TITLE_REQUIRED`) і D2 (`ROOM_UNAVAILABLE`) повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 → `422 TITLE_REQUIRED`, D2 → `409 ROOM_UNAVAILABLE`; кількість документів лишається N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-45 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:94-98 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:203-242 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:338-347 @ 80200fe` — D1–D3 ловить локальна валідація: помилки `title`, `description`, `attendeeCount` передаються у `FieldError` під відповідним полем.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі», D2 — біля «Опис», D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:39-40 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39 @ 80200fe` — авторизація виконується в middleware до читання тіла запиту.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** неавтентифікований запит із `foo` → `401`.

### RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:290 @ 80200fe` — порядок у коді збігається з очікуваним, `code` бере перша помилка (`??=`): D1 — JSON, D2 — кімната, D3 — активність, D4–D8 — порядок полів, D9 — вікно раніше за ліміт, D10 — ліміт раніше за перетин.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1–D10 — коди з таблиці набору.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:61 @ 80200fe` — відповідь `409` містить лише сталі `code`, `message` і `fieldErrors.startTime`; дані X назовні не передаються.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE` без `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:132-135 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:158 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71 @ 80200fe` — тіло — `ApiErrorResponse` з `code`, `message`, `fieldErrors`; для порожнього `title` заповнено всі три.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `422`, тіло містить `code` = `TITLE_REQUIRED`, `message`, `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:85-89 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:77-79 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:134 @ 80200fe` — кнопка ставить `formOpen` = `true`, модальне вікно має заголовок «Нове бронювання». У написі кнопки повноширинний «＋», а не «+» — це важливо для пошуку за текстом.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** натискання кнопки відкриває форму «Нове бронювання».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:31-36 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:91-95 @ 80200fe` — після успіху `onCreated` закриває форму й показує повідомлення «Бронювання створено ✓» (зникає через 3,2 с).
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження видно (REQ-22.2.1).

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:20 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:34 @ 80200fe`; `frontend/src/pages/BookingsPage.tsx:57-82 @ 80200fe` — нове бронювання додається в локальний стан сторінки одразу після `201`. Завантаження списку із сервера (`RB-16`) у цій ревізії немає, тож передумова TC тут не виконана.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після імплементації `RB-16` нове бронювання з'являється без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:43-75 @ 80200fe`; `frontend/src/features/bookings/createValidation.ts:81-93 @ 80200fe` — у гілці помилки `fields` не змінюються; скидання відбувається лише при відкритті форми.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після `409` усі сім полів зберігають введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:127-129 @ 80200fe`; `frontend/src/features/bookings/CreateBookingModal.tsx:142-149 @ 80200fe` — `pending` вмикається до запиту й вимикається у `finally`; кнопка має `disabled={pending || …}`. Напис на цей час змінюється на «Бронюю…».
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** за затримки 5 с кнопка вимкнена до отримання відповіді.

### RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` — невідоме поле `foo` заборонене `Disallow` → `400 INVALID_REQUEST`. Тіло з `code` формується лише в середовищі Development: в інших `ThrowOnBadRequest` за замовчуванням вимкнено, і фреймворк поверне `400` без тіла.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит із `foo` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — невдале читання JSON відбувається до виклику сервісу, тож `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту з `foo` кількість документів лишається N.

### RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` — об'єкт не читається як `string` → `JsonException` → `400 INVALID_REQUEST`. Тіло з `code` формується лише в середовищі Development: в інших `ThrowOnBadRequest` за замовчуванням вимкнено, і фреймворк поверне `400` без тіла.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит із `title` = `{"text": "Planning"}` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:10 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — невдале читання JSON відбувається до виклику сервісу, тож `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту з `title` = `{"text": "Planning"}` кількість документів лишається N.

### RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` — дріб не читається як `int?` → `JsonException` → `400 INVALID_REQUEST`. Тіло з `code` формується лише в середовищі Development: в інших `ThrowOnBadRequest` за замовчуванням вимкнено, і фреймворк поверне `400` без тіла.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит із `attendeeCount` = `4.5` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — невдале читання JSON відбувається до виклику сервісу, тож `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту з `attendeeCount` = `4.5` кількість документів лишається N.

### RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` — поля `id` у запиті немає, `Disallow` → `400 INVALID_REQUEST`. Тіло з `code` формується лише в середовищі Development: в інших `ThrowOnBadRequest` за замовчуванням вимкнено, і фреймворк поверне `400` без тіла.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** запит із клієнтським `id` → `400`, `code` = `INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — невдале читання JSON відбувається до виклику сервісу, тож `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** після запиту з клієнтським `id` кількість документів лишається N.

### RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:14-17 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe` — D1: об'єкт у `title` не читається як `string`; D2: невідомий ключ `$set` заборонений → `400 INVALID_REQUEST`. Тіло з `code` формується лише в середовищі Development: в інших `ThrowOnBadRequest` за замовчуванням вимкнено, і фреймворк поверне `400` без тіла.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — D1, D2: невдале читання JSON відбувається до виклику сервісу, тож `InsertAsync` не досягається.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1, D2 — кількість документів лишається N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37 @ 80200fe` — D1–D3: рядки проходять лише `Trim()` і перевірку довжини, вміст не змінюється. Стандартний `System.Text.Json` екранує кутові дужки й лапки (`\u003C` тощо), тому порівнювати треба розпарсений JSON, а не сирий текст.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** D1–D3 → `201`, значення після парсингу дорівнює надісланому.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — D1–D3: значення записуються як рядкові поля типізованого документа, а не як частина запиту до БД.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** D1–D3 — значення в документі дорівнює надісланому.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94 @ 80200fe` — `Trim()` дає `Planning meeting`; 10:00–11:00 за Варшавою в листопаді = 09:00Z–10:00Z.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` видно лише після виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком. Поля в БД мають імена з властивостей C# (`_id`, `OwnerId`, `StartAt`, `Status`…), бо camelCase-конвенції немає; шукати їх треба саме так.
- **Перевірити в runtime:** у документі `title` = `"Planning meeting"`, 09:00Z і 10:00Z 2030-11-05.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141 @ 80200fe` — приклад проходить усі перевірки: 4 ≤ 8, 60 хв, вівторок, у робочих годинах, 2 год до початку, 0 активних.
- **Чому статичного аналізу недостатньо:** фактичний HTTP-код і тіло відповіді формуються під час виконання. Керування серверним часом у коді немає (`TimeProvider.System`, `BookingFeatureExtensions.cs:13`), тож час із передумови треба задати поза застосунком.
- **Перевірити в runtime:** `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25 @ 80200fe` — опція має шаблон `{room.name} · {room.capacity} місць`, дані приходять з API.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** опція «Рубін · 4 місць» у списку.

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:137-151 @ 80200fe` — обидві кнопки є у футері; напис «Забронювати» залежить від `pending`.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** у відкритій формі видно «Скасувати» й «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:40-53 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-70 @ 80200fe` — оголошено summary, схему запиту, `201` і помилки `400`, `401`, `404`, `409`, `422` зі спільним `ApiErrorResponse`; вимогу автентифікації додає трансформер. Scalar доступний лише в Development.
- **Чому статичного аналізу недостатньо:** рендер і поведінку в браузері код не доводить.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно всі перелічені елементи.

### RUNTIME: REQ-26.2 [API] — OpenAPI-специфікація містить операцію `POST /api/bookings`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:43 @ 80200fe` — маршрут зареєстровано; специфікація віддається лише в Development.
- **Чому статичного аналізу недостатньо:** специфікація генерується фреймворком під час роботи.
- **Перевірити в runtime:** OpenAPI JSON містить `POST /api/bookings`.

### RUNTIME: REQ-26.3 [API] — Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24 @ 80200fe`; `frontend/src/features/bookings/api.ts:39-41 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:59-66 @ 80200fe`; `backend/Neovercity.RoomBooking.Api/Program.cs:42 @ 80200fe` — форма викликає `GET /api/rooms`, цей маршрут зареєстровано; специфікація віддається лише в Development.
- **Чому статичного аналізу недостатньо:** специфікація генерується фреймворком під час роботи.
- **Перевірити в runtime:** OpenAPI JSON містить `GET /api/rooms`.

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
