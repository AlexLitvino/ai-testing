# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fee` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fee` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fee` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fee` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fee` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fee` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fee` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-22` @ `80200fee` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54,63-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fee` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65,187-191` @ `80200fee` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,35-43` @ `80200fee` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fee` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fee` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fee` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fee` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fee` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fee` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23,29-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fee` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fee` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fee` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182,194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fee` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182,194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fee` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fee` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fee` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:94` @ `80200fee` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fee` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:51-56` @ `80200fee` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fee` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fee` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fee` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` @ `80200fee` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fee` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fee` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fee` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fee` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fee` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fee` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fee` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fee` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fee` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fee` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fee` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fee` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fee` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-34,46-62` @ `80200fee` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-34,46-62` @ `80200fee` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fee` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fee` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fee` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fee` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:47-51,64-72,94` @ `80200fee` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,203-242` @ `80200fee` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fee` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62` @ `80200fee` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fee` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fee` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:44-48,85-89` @ `80200fee` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fee` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:20,31-36,57-82` @ `80200fee` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` @ `80200fee` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fee` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fee` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fee` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fee` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49,99-108` @ `80200fee` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fee` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-95` @ `80200fee` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fee` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fee` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fee` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fee` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fee` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fee` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56` @ `80200fee` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:8,21-35` + `backend/Neovercity.RoomBooking.Api/Program.cs:43` @ `80200fee` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `frontend/src/features/bookings/api.ts:39-41` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:7,17-24` + `backend/Neovercity.RoomBooking.Api/Program.cs:42` @ `80200fee` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fee`.
- **Очікувано:** після зміни конфігу на 10:00–17:00, 30–120 хв і ліміт 3 підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** підказка — жорстко заданий текст «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не отримує значень конфігу, тому після зміни робочих годин і тривалості текст не зміниться. Збігається лише ліміт 3.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` @ `80200fee`.
- **Очікувано:** після зміни параметра в конфігу сервер відповідає за новим значенням: D1 `422 OUTSIDE_OFFICE_HOURS`, D2 `422 INVALID_TIME_RANGE`, D3 `422 OUTSIDE_BOOKING_WINDOW`, D4 `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** правила справді читають значення з `BookingOptions`, але через `IOptions`: значення фіксується при першому зверненні й не оновлюється до перезапуску процесу. TC не вказує перезапуск, тому розбіжність умовна (правило 11): без перезапуску D1–D3 рахуються за старими 09:00–18:00, 240 хв і 30 днями, і замість `422` можливий `201`. Після перезапуску всі набори відповідають очікуванню. D4 збігається в будь-якому разі, бо ліміт у конфігу вже 3. У runtime: виконати набори без перезапуску та після нього.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee`.
- **Очікувано:** для D1–D5 (рядок, число, `null`, об'єкт, масив у `ownerId`) код відповіді `201`.
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `[JsonUnmappedMemberHandling(Disallow)]` забороняє невідомі поля; винятку для `ownerId` немає. Десеріалізація падає на самому ключі незалежно від типу значення, тож усі набори D1–D5 отримують `400`.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee`.
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A), а не значенню з тіла.
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `[JsonUnmappedMemberHandling(Disallow)]` забороняє невідомі поля; винятку для `ownerId` немає. Запит відхиляється з `400`, бронювання й `ownerId` у відповіді немає. Сам власник при створенні береться із сесії (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77`), але до цього коду запит не доходить.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee`.
- **Очікувано:** крок 1 — `201`; у документі `ownerId` дорівнює користувачу сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `[JsonUnmappedMemberHandling(Disallow)]` забороняє невідомі поля; винятку для `ownerId` немає. Запит відхиляється з `400`, документ не створюється. Фактичні імена полів у БД: `OwnerId`, `_id`.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-34,46-62` @ `80200fee`.
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** `HasOverlapAsync` і `InsertAsync` — дві окремі операції без транзакції, блокування чи унікального індексу; обмеження прямо зазначене в коментарі `BookingStore.cs:46`. Обидва запити можуть пройти перевірку до вставки першого документа. Тоді обидва отримують `201`. Розбіжність проявляється не щоразу; у runtime потрібна серія паралельних спроб.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-34,46-62` @ `80200fee`.
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на `12:00`–`13:00`.
- **Фактично:** `HasOverlapAsync` і `InsertAsync` — дві окремі операції без транзакції, блокування чи унікального індексу; обмеження прямо зазначене в коментарі `BookingStore.cs:46`. Обидва запити можуть пройти перевірку до вставки першого документа. Тоді створюються два `Confirmed`-документи на той самий інтервал. Проявляється не щоразу. Фактичні імена полів у БД: `RoomId`, `Status`, `StartAt`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee`.
- **Очікувано:** за 4 активних бронювань рівно один із двох запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** у конфігу `ActiveBookingLimit` = 3 (так само в `BookingOptions.cs:23`), перевірка — `activeCount >= ActiveBookingLimit`. За 4 активних обидва запити отримують `422 ACTIVE_BOOKING_LIMIT`. Крім того, підрахунок і вставка не атомарні: навіть із лімітом 5 обидва паралельні запити могли б отримати `201`.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee`.
- **Очікувано:** після двох одночасних запитів у користувача рівно 5 confirmed-бронювань, що ще не завершилися.
- **Фактично:** у конфігу `ActiveBookingLimit` = 3 (так само в `BookingOptions.cs:23`), перевірка — `activeCount >= ActiveBookingLimit`. Обидва запити відхиляються, залишається 4 документи. Крім того, підрахунок і вставка не атомарні: із лімітом 5 можливі 6 документів. Фактичні імена полів у БД: `OwnerId`, `Status`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fee`.
- **Очікувано:** D1 (4 активних) — `201`; D2 (5 активних) — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** у конфігу `ActiveBookingLimit` = 3 (так само в `BookingOptions.cs:23`), перевірка — `activeCount >= ActiveBookingLimit`. Проблемний набір — D1: 4 ≥ 3, тому відповідь `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 відповідає очікуванню; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fee`.
- **Очікувано:** D1 (бронювання триває) — `422 ACTIVE_BOOKING_LIMIT`; D2 (бронювання завершилося) — `201`.
- **Фактично:** у конфігу `ActiveBookingLimit` = 3 (так само в `BookingOptions.cs:23`), перевірка — `activeCount >= ActiveBookingLimit`. Завершене бронювання правильно випадає з підрахунку (`EndAt > nowUtc`), але в D2 лишаються 4 активних, 4 ≥ 3 → `422 ACTIVE_BOOKING_LIMIT` замість `201`. D1 відповідає очікуванню; підтвердити в runtime. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** D1 (`foo` + неіснуюча кімната) — `400 INVALID_REQUEST`; D2–D10 — перша помилка за порядком перевірок.
- **Фактично:** проблемний набір — D1. Структура перевіряється до пошуку кімнати, код `400` забезпечено, але `code` залежить від середовища. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. D2–D10 відповідають очікуванню: порядок у коді — кімната → `ROOM_INACTIVE` → title → description → attendeeCount → інтервал → робочі години → вікно → ліміт → перетин, `code` береться від першої помилки. Їх теж підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fee`.
- **Очікувано:** під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** під полем виводиться мітка кімнати «Рубін» і текст «· місткість: 4 осіб». Є префікс «·» і слово з малої літери; рядка «Місткість: 4 осіб» немає. Число місткості береться з обраної кімнати правильно.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для додаткового поля `foo`.
- **Фактично:** Поле `foo` відхиляється (`Disallow`), код `400` забезпечено. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. У runtime: зафіксувати середовище й перевірити саме `code` у тілі.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для `title` = `{"text": "Planning"}`.
- **Фактично:** Об'єкт не десеріалізується в `string?`, код `400` забезпечено. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. У runtime: зафіксувати середовище й перевірити саме `code` у тілі.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для `attendeeCount` = `4.5`.
- **Фактично:** Дробове число не десеріалізується в `int?`, код `400` забезпечено. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. У runtime: зафіксувати середовище й перевірити саме `code` у тілі.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для додаткового поля `id`.
- **Фактично:** Поля `id` у моделі запиту немає, воно відхиляється (`Disallow`), код `400` забезпечено. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. У runtime: зафіксувати середовище й перевірити саме `code` у тілі.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:13-30` @ `80200fee`.
- **Очікувано:** D1 (`title` = `{"$ne": null}`) і D2 (ключ `$set`) — `400 INVALID_REQUEST`.
- **Фактично:** D1 не десеріалізується в `string?`, D2 — невідоме поле; код `400` забезпечено для обох наборів. У .NET помилка прив'язки тіла стає винятком лише в `Development` (`RouteHandlerOptions.ThrowOnBadRequest`; у `Program.cs` не перевизначено). Тоді `JsonRequestExceptionHandler` повертає `400 INVALID_REQUEST`. В іншому середовищі буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тож розбіжність умовна (правило 11): `docker-compose.yml` задає `Development`, а деплой в Azure (`.github/workflows/ci-cd.yml`) середовища не задає. У runtime: зафіксувати середовище й перевірити саме `code` у тілі.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fee`.
- **Очікувано:** D1 (`title` = `123`), D2 (`attendeeCount` = `"4"`), D3 (`title` = `["Planning"]`) — не `2xx`.
- **Фактично:** проблемний набір — D2. Модель має `int? AttendeeCount`, а HTTP JSON-опції ASP.NET Core (Web defaults) дозволяють читати числа з рядків (`NumberHandling = AllowReadingFromString`); `Program.cs:14-17` цього не змінює. `"4"` читається як 4, запит проходить і отримує `201`. D1 і D3 не десеріалізуються в `string?` і відхиляються; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fee`.
- **Очікувано:** для D1–D3 кількість документів = N.
- **Фактично:** проблемний набір — D2. Модель має `int? AttendeeCount`, а HTTP JSON-опції ASP.NET Core (Web defaults) дозволяють читати числа з рядків (`NumberHandling = AllowReadingFromString`); `Program.cs:14-17` цього не змінює. `"4"` читається як 4, документ створюється, кількість стає N+1. D1 і D3 відхиляються до сервісу; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:49,99-108` @ `80200fee`.
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилок із `fieldErrors` пишеться лише `booking create failed owner={OwnerId} fields={Fields}` — власник і кількість полів. `error.Code` не логується, причини `TITLE_REQUIRED` у записі немає. Маркер `⚠ неузгоджено` лишається.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fee`.
- **Очікувано:** підказка «… · крок 15 хв · до 5 активних броней».
- **Фактично:** жорстко заданий текст закінчується на «до 3 активних броней»; ліміт у конфігу теж 3. Решта тексту збігається.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — відсутній `roomId` (D1) і `"not-a-uuid"` (D2) не проходять `Guid.TryParse` → `INVALID_REQUEST`, `400`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 і D2 отримують не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — для D1 і D2 сервіс повертає помилку до `InsertAsync` (`:94`).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після D1 і D2 кількість документів лишається N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fee` — `Description` необов'язкове; відсутнє значення нормалізується в `null` без помилки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без ключа `description` отримує `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — відсутній `attendeeCount` дає помилку поля «Required.», `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без ключа `attendeeCount` отримує не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — за відсутнього `attendeeCount` сервіс повертає помилку до `InsertAsync` (`:94`).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту без `attendeeCount` кількість документів лишається N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — відсутній `date` дає помилку поля «Required.», `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без ключа `date` отримує не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — за відсутнього `date` сервіс повертає помилку до `InsertAsync` (`:94`).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту без `date` кількість документів лишається N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — відсутній `startTime` дає помилку поля «Required.», `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без ключа `startTime` отримує не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — за відсутнього `startTime` сервіс повертає помилку до `InsertAsync` (`:94`).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту без `startTime` кількість документів лишається N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — відсутній `endTime` дає помилку поля «Required.», `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без ключа `endTime` отримує не `2xx` (за кодом — `400`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fee` — за відсутнього `endTime` сервіс повертає помилку до `InsertAsync` (`:94`).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту без `endTime` кількість документів лишається N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fee` — `Location` будується як `/api/bookings/{booking.Id}`, у тілі той самий `Id`. `BookingResponse` має всі 16 полів, `_id` немає (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1); поля скасування = `null` (REQ-6.4.2). Відповідь будується з того самого об'єкта, що записується в БД (REQ-6.6).
- **Чому статичного аналізу недостатньо:** заголовок, серіалізоване тіло й збережений документ існують лише після виконання.
- **Перевірити в runtime:** `Location`, склад полів, `null` у полях скасування та збіг відповіді з документом. Фактичні імена полів у БД: PascalCase (`OwnerId`, `RoomId`, …), `id` зберігається як `_id`. **Ризик поза умовами TC:** відповідь містить `createdAt`/`updatedAt` із точністю .NET (до 100 нс), а BSON Date зберігає мілісекунди. За незафіксованого часу значення розійдуться в долях мілісекунди; за `08:00:00.000` розбіжності немає.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fee` — 10:00–11:00 `Europe/Warsaw` у листопаді конвертується в 09:00–10:00 UTC; у відповіді дати мають `DateTimeKind.Utc`, тож серіалізуються із суфіксом `Z`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` @ `80200fee` — відповідь будується лише з нового документа; дані знайдених бронювань у неї не потрапляють. Інтервал 14:00–15:00 не перетинається з X.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` та `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fee` — ендпоінт вимагає авторизації; для запиту без сесії `OnRedirectToLogin` повертає `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без автентифікації отримує `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-22` @ `80200fee` — маршрут `/bookings` обгорнуто в `RequireAuth`; без користувача виконується перехід на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії перенаправляє на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54,63-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fee` — `ownerId` береться з `ClaimTypes.NameIdentifier` сесії; вимог до ролей немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `201`; `ownerId` у відповіді = ідентифікатор користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65,187-191` @ `80200fee` — список форми приходить із `GET /api/rooms`, який вибирає лише `IsActive` = `true`. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** D1: «Сапфір» є в списку; D2: «Опал» відсутній. Фактичні імена полів у БД: `IsActive`, `Name`, `Capacity` (колекція `rooms`).

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,35-43` @ `80200fee` — під час збереження сервер заново читає кімнату з БД і для неактивної повертає `422 ROOM_INACTIVE`; форма список кімнат після відкриття не оновлює.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** після деактивації кімнати R надсилання форми дає `422 ROOM_INACTIVE`. Фактичні імена полів у БД: `IsActive` (колекція `rooms`).

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` @ `80200fee` — якщо `FindByIdAsync` не знаходить кімнати, повертається `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `404`, `code` = `"ROOM_NOT_FOUND"`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fee` — для `IsActive` = `false` повертається `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `422`, `code` = `"ROOM_INACTIVE"`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fee` — до `title` застосовується лише `Trim()`; внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fee` — у документ записується `title` після `Trim()`; внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** у документі `title` = `"Sprint   planning"`. Фактичні імена полів у БД: `Title`, `_id`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fee` — помилка `TITLE_TOO_LONG` виникає лише за довжини понад 100: 100 символів проходять, 101 — ні. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fee` — `null` і відсутній `title` (D3, D4) та порожній після `Trim()` (D1, D2) дають `TITLE_REQUIRED` зі статусом `422`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1–D4 — `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23,29-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fee` — порожня назва й назва з пробілів дають локальну помилку, `onSubmit` завершується до виклику API. Сервер теж відхиляє такий `title`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** D1 і D2: після «Забронювати» кількість документів лишається N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fee` — довжина рахується після `Trim()`, помилка — лише понад 1000: D1 і D3 проходять, D2 дає `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 DESCRIPTION_TOO_LONG`; D3 — `201`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fee` — порожній рядок, пробіли й `null` нормалізуються в `null` перед записом.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** D1–D3: `201`, у документі `description` = `null`. Фактичні імена полів у БД: `Description`, `_id`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182,194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fee` — `description` проходить лише `Trim()`; HTML і Markdown не обробляються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1, D2: `201`; `description` без змін. Порівнювати розібране JSON-значення: у сирому тілі кутові дужки можуть бути екрановані як `\u003C`/`\u003E`.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182,194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fee` — у документ записується `description` після `Trim()` без обробки HTML чи Markdown.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** D1, D2: `description` у документі без змін. Фактичні імена полів у БД: `Description`, `_id`.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fee` — значення менше 1 дає `ATTENDEE_COUNT_OUT_OF_RANGE` зі статусом `422`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `attendeeCount` = `0` → `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fee` — значення понад місткість кімнати дає `CAPACITY_EXCEEDED`: 9 > 8.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `attendeeCount` = `9` → `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:94` @ `80200fee` — форма перевіряє 6 за раніше завантаженою місткістю 8 і надсилає запит; сервер читає кімнату заново й порівнює 6 із 4.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** після зменшення місткості надсилання форми дає `422 CAPACITY_EXCEEDED`. Фактичні імена полів у БД: `Capacity` (колекція `rooms`).

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fee` — 1 і 8 за місткості 8 не потрапляють у жодну гілку помилки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 (`1`) і D2 (`8`) — `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:51-56` @ `80200fee` — обидва часи рахуються в межах однієї дати; 11:00–10:00 дає від'ємну тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fee` — час конвертується через часовий пояс `Europe/Warsaw`; у липні (UTC+2) 10:00–11:00 → 08:00–09:00 UTC.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fee` — у документ записуються UTC-значення; у липні 10:00–11:00 → 08:00–09:00 UTC.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`. Фактичні імена полів у БД: `StartAt`, `EndAt`, `_id`. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fee` — дата й час розбираються строго за `yyyy-MM-dd` і `HH:mm`; D1–D6 не розбираються → `400 INVALID_REQUEST`. Це перевірка в сервісі, тому `code` не залежить від середовища.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1–D6 — `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` @ `80200fee` — форма надсилає введені дату й час рядками без перерахунку в пояс пристрою; у UTC їх переводить сервер за `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** за поясу `America/New_York` у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`. Фактичні імена полів у БД: `StartAt`, `EndAt`, `_id`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fee` — якщо початок або кінець не кратний 15 хв, повертається `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 і D2 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fee` — нульова тривалість дає `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** 10:00–10:00 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fee` — межі 30 і 240 хв включні: 30 і 240 проходять, 15 і 255 — ні.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 INVALID_TIME_RANGE`; D3 — `201`; D4 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fee` — помилка лише за початку раніше 09:00; рівно 09:00 проходить.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** 09:00–10:00 → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fee` — помилка лише за кінця пізніше 18:00; рівно 18:00 проходить.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** 17:00–18:00 → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fee` — 30 хв — допустимий інтервал, а початок о 18:00 і кінець о 18:30 дають `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** 18:00–18:30 → `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fee` — субота й неділя відхиляються (D1, D2); п'ятниця й понеділок проходять (D3, D4); 08:45 раніше відкриття (D5), 18:15 пізніше закриття (D6).
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1, D2, D5, D6 — `422 OUTSIDE_OFFICE_HOURS`; D3, D4 — `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fee` — помилка лише за `startAt` раніше ніж серверний час + 30 хв: рівно 30 хв (D1) проходить, 29 хв 59 с (D2) — ні.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище. **Ризик поза умовами TC:** якщо час не зафіксовано, а він іде далі, D1 дасть `422` уже через частку секунди.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fee` — остання дозволена дата — офісна дата моменту «серверний час + 30 днів»: для D1 і D2 це 2030-12-05, для D3 — 2030-12-06.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`; D3 — `201`. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fee` — форма не перевіряє вікно бронювання й надсилає запит; сервер порівнює 08:15 UTC зі своїм часом 08:00 UTC + 30 хв.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** незалежно від годинника пристрою — `422 OUTSIDE_BOOKING_WINDOW`. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fee` — сервер відхиляє запит за своїм часом до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** кількість документів лишається N. Умова запуску: сервер бере час із `TimeProvider`, а в коді зареєстровано лише `TimeProvider.System` (`backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:13`), тож керований час має забезпечити тестове середовище.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fee` — перетин вимагає, щоб наявне бронювання починалося строго раніше нового кінця й закінчувалося строго пізніше нового початку; суміжні інтервали D1 і D2 умову не виконують.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 і D2 — `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fee` — перетин шукається лише за тим самим `RoomId`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fee` — перетин перевіряється за кімнатою, статусом і часом без огляду на власника; у D2 1 активне бронювання не досягає ліміту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1 і D2 — `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fee` — підрахунок обмежено `OwnerId` поточного користувача; бронювання B не враховуються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** користувач A без активних бронювань отримує `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` @ `80200fee` — `Id` — серверний GUID, той самий у відповіді; `OwnerId` із сесії (REQ-19.2.1); `TimeZone` = `Europe/Warsaw` (REQ-19.5.1); `Status` = `Confirmed` (REQ-19.6.1); `Version` = 1 (REQ-19.7.1); `CreatedAt` і `UpdatedAt` з одного значення (REQ-19.8.1); `CancelledAt` = `null` (REQ-19.9.1); дати мають тип `DateTime`, який драйвер пише як BSON Date (REQ-19.10.1); вставка одна (REQ-19.12).
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** усі перелічені значення й типи в документі, кількість документів N+1. Фактичні імена полів у БД: PascalCase (`OwnerId`, `TimeZone`, `Status`, `Version`, `CancelledAt`, `CreatedAt`, `UpdatedAt`, `StartAt`, `EndAt`), `id` зберігається як `_id`.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:47-51,64-72,94` @ `80200fee` — помилка валідації (D1) і перетин (D2) повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** D1 — `422 TITLE_REQUIRED`, D2 — `409 ROOM_UNAVAILABLE`; в обох кількість документів лишається N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,203-242` @ `80200fee` — для D1–D3 локальна валідація ставить помилку саме полям `title`, `description`, `attendeeCount`, а `FieldError` виводиться під відповідним полем. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fee` — авторизація виконується в middleware до розбору тіла запиту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит без автентифікації з полем `foo` отримує `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62` @ `80200fee` — `HasOverlapAsync` повертає лише `bool`; тіло `409` має фіксовані `code`, `message` і `fieldErrors.startTime`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає даних бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fee` — помилка повертається як `ApiErrorResponse` із `Code`, `Message`, `FieldErrors`; для порожнього `title` заповнені всі три.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** `422`; у тілі `code` = `"TITLE_REQUIRED"`, `message` і `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:44-48,85-89` @ `80200fee` — кнопка викликає `setFormOpen(true)`, що відкриває модалку «Нове бронювання». У коді на кнопці повноширинний плюс `＋` (U+FF0B), а не `+`: врахувати в пошуку за текстом.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** натискання кнопки відкриває форму «Нове бронювання».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fee` — після успішної відповіді `onCreated` закриває форму й показує повідомлення «Бронювання створено ✓» (REQ-22.2.1), яке зникає через 3,2 с.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження показано.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:20,31-36,57-82` @ `80200fee` — після `201` бронювання додається в список на сторінці без перезавантаження. Список живе лише у стані сторінки: `GET /api/bookings` у цій ревізії немає.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері. Передумова TC (`RB-16` імплементовано) цією ревізією не забезпечена.
- **Перевірити в runtime:** після імплементації `RB-16` нове бронювання з'являється у «Мої бронювання» без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` @ `80200fee` — у разі помилки API змінюються лише повідомлення й `pending`; значення полів скидаються тільки при новому відкритті форми.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** після `409 ROOM_UNAVAILABLE` усі 7 полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fee` — `pending` вмикається перед запитом і вимикається після відповіді; кнопка має `disabled={pending || rooms.length === 0}`. На час запиту її текст змінюється на «Бронюю…». Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** рендер і реакція інтерфейсу спостерігаються лише в браузері.
- **Перевірити в runtime:** із затримкою 5 с кнопка надсилання вимкнена до отримання відповіді; шукати її не лише за текстом «Забронювати».

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` — Невідоме поле `foo` заборонене (`Disallow`): десеріалізація падає до виклику обробника, тож `InsertAsync` не виконується. Це не залежить від середовища.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту з `foo` кількість документів лишається N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` — Об'єкт у `title` не читається як `string?`: десеріалізація падає до виклику обробника, тож `InsertAsync` не виконується. Це не залежить від середовища.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту з об'єктом у `title` кількість документів лишається N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` — `4.5` не читається як `int?`: десеріалізація падає до виклику обробника, тож `InsertAsync` не виконується. Це не залежить від середовища.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту з `attendeeCount` = `4.5` кількість документів лишається N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` — Невідоме поле `id` заборонене (`Disallow`): десеріалізація падає до виклику обробника, тож `InsertAsync` не виконується. Це не залежить від середовища.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після запиту з клієнтським `id` кількість документів лишається N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:40-44` @ `80200fee` — D1 — об'єкт у рядковому полі, D2 — невідомий ключ `$set`: десеріалізація падає до виклику обробника, тож `InsertAsync` не виконується. Це не залежить від середовища.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** після наборів D1 і D2 кількість документів лишається N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155,182` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fee` — `title` і `description` — рядки, до яких застосовується лише `Trim()`; HTML і схожий на оператори текст не обробляються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** D1–D3: `201`, значення без змін. Порівнювати розібране JSON-значення, бо в сирому тілі кутові дужки можуть бути екрановані.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fee` — значення записуються як рядки типізованого документа, а не як частина запиту до БД.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** D1–D3: значення в документі без змін. Фактичні імена полів у БД: `Title`, `Description`, `_id`.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fee` — `title` обрізається до `Planning meeting`; 10:00–11:00 за Варшавою → 09:00–10:00 UTC.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту видно лише при виконанні.
- **Перевірити в runtime:** у документі `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`. Фактичні імена полів у БД: `Title`, `StartAt`, `EndAt`, `_id`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-95` @ `80200fee` — дані прикладу проходять усі перевірки: кімната активна, 4 ≤ 8, 60 хв, робочі години, початок через 1 год, 0 активних бронювань.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час обробки HTTP-запиту; по коду доведено лише гілку, яка їх повертає.
- **Перевірити в runtime:** запит із прикладу тікета отримує `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fee` — опція має шаблон `{room.name} · {room.capacity} місць`, тобто «Рубін · 4 місць». Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** текст опції залежить від даних кімнати й рендеру.
- **Перевірити в runtime:** у списку є опція «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fee` — «Скасувати» задано завжди; «Забронювати» показується, поки `pending` = `false`.
- **Чому статичного аналізу недостатньо:** текст другої кнопки залежить від стану форми.
- **Перевірити в runtime:** у відкритій формі є кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56` @ `80200fee` — для ендпоінта задано summary, схеми запиту й відповіді, коди `400`, `401`, `404`, `409`, `422` зі схемою `ApiErrorResponse`; вимогу автентифікації додає трансформер.
- **Чому статичного аналізу недостатньо:** Scalar будує сторінку з OpenAPI-документа під час виконання.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно всі перелічені елементи. Scalar доступний лише в `Development`.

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
