# Create room booking — Code Review

Тікет: `RB-13`
Тест-кейси: `RB-13-test-cases-v6.md`
PR Summary: `RB-13-pr-summary-v10.md`
Код: `neoversity-ak/room-booking / PR #7 / 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:маршрут /bookings` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:LoginAsync` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-51` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-94` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-72` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` + `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75` + `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-230` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:AddOpenApiDocumentation` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Program.cs:43` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:MapOpenApiDocumentation` @ `80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `frontend/src/features/bookings/api.ts:39-41` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `backend/Neovercity.RoomBooking.Api/Program.cs:42` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:MapOpenApiDocumentation` @ `80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** після зміни конфігу на 10:00–17:00, 30–120 хв і ліміт 3 підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки жорстко заданий у JSX: «Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Форма не отримує конфіг із бекенда (API-клієнт форми має лише `GET /api/rooms` і `POST /api/bookings`, `api.ts:39-45`), тож після зміни конфігу години й тривалість лишаться старими.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** інакше валідний запит із `ownerId` у тілі → `201` (D1–D5).
- **Фактично:** `CreateBookingRequest` має `JsonUnmappedMemberHandling.Disallow` і не має властивості `OwnerId` (`CreateBookingRequest.cs:5-21`); та сама заборона задана глобально (`Program.cs:14-17`). Ключ `ownerId` у тілі спричиняє помилку десеріалізації та статус 400 ще до обробника. Розбіжність є в усіх наборах D1–D5, бо тип значення не має ролі.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** відповідь містить `ownerId` користувача сесії (A), а не користувача B.
- **Фактично:** `CreateBookingRequest` має `JsonUnmappedMemberHandling.Disallow` і не має властивості `OwnerId` (`CreateBookingRequest.cs:5-21`); та сама заборона задана глобально (`Program.cs:14-17`). Ключ `ownerId` у тілі спричиняє помилку десеріалізації та статус 400 ще до обробника. Бронювання не створюється, `ownerId` у відповіді немає. Сам власник у коді береться із сесії (`BookingFeatureExtensions.cs:54-66`), але цей шлях не досягається.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`
- **Очікувано:** `201`; документ у `bookings` має `ownerId` = користувач A.
- **Фактично:** `CreateBookingRequest` має `JsonUnmappedMemberHandling.Disallow` і не має властивості `OwnerId` (`CreateBookingRequest.cs:5-21`); та сама заборона задана глобально (`Program.cs:14-17`). Ключ `ownerId` у тілі спричиняє помилку десеріалізації та статус 400 ще до обробника. Документ не створюється, тож перевіряти нічого.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`
- **Очікувано:** рівно один із двох одночасних запитів отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка перетину (`CreateBookingService.cs:64`) і вставка (`CreateBookingService.cs:94`) — окремі операції без транзакції чи блокування, а індекс `ix_bookings_room_status_time` не унікальний (`BookingStore.cs:17-23`). Коментар `BookingStore.cs:46` прямо це визнає. Якщо обидва запити пройдуть перевірку до першої вставки, обидва отримають `201`. Розбіжність проявляється не щоразу: у runtime повторити паралельний запуск багато разів.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на 12:00–13:00.
- **Фактично:** перевірка перетину (`CreateBookingService.cs:64`) і вставка (`CreateBookingService.cs:94`) — окремі операції без транзакції чи блокування, а індекс `ix_bookings_room_status_time` не унікальний (`BookingStore.cs:17-23`). Коментар `BookingStore.cs:46` прямо це визнає. За гонки в БД з’являться два `Confirmed`-документи на той самий інтервал. Розбіжність проявляється не щоразу: у runtime повторити паралельний запуск багато разів.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`
- **Очікувано:** за 4 активних бронювань один із двох одночасних запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у коді — 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), відмова настає за `activeCount >= ActiveBookingLimit` (`CreateBookingService.cs:54`). За 4 активних обидва запити отримають `422`. Після виправлення ліміту лишається гонка: підрахунок і вставка не атомарні (`CreateBookingService.cs:53-94`), тож обидва запити можуть пройти.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-94` @ `80200fe`
- **Очікувано:** після двох одночасних запитів у користувача A рівно 5 активних confirmed-бронювань.
- **Фактично:** ліміт у коді — 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), відмова настає за `activeCount >= ActiveBookingLimit` (`CreateBookingService.cs:54`). Обидва запити буде відхилено, у БД лишиться 4 документи. Після виправлення ліміту лишається гонка: підрахунок і вставка не атомарні (`CreateBookingService.cs:53-94`), тож обидва запити можуть пройти.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`
- **Очікувано:** D1: 4 активні → `201`; D2: 5 активних → `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт у коді — 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), відмова настає за `activeCount >= ActiveBookingLimit` (`CreateBookingService.cs:54`). Проблемний набір D1: четверта активна вже понад ліміт, тож сервер поверне `422` замість `201`. D2 коду відповідає.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fe`
- **Очікувано:** D1: бронювання триває → `422 ACTIVE_BOOKING_LIMIT`; D2: бронювання завершилося, лишилося 4 активні → `201`.
- **Фактично:** ліміт у коді — 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), відмова настає за `activeCount >= ActiveBookingLimit` (`CreateBookingService.cs:54`). Проблемний набір D2: завершене бронювання коректно не рахується (`BookingStore.cs:43`), але 4 активні все одно понад ліміт 3 → `422` замість `201`. D1 коду відповідає.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` @ `80200fe`
- **Очікувано:** D1: `400 INVALID_REQUEST`; D2–D10 — перша помилка за порядком перевірок.
- **Фактично:** проблемний набір D1 (`foo` у тілі): помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді. D2–D10 коду відповідають: порядок кімната → активність → title → description → attendeeCount → інтервал → години → вікно → ліміт → перетин дотримано (`CreateBookingService.cs:27-72`, `BookingCreateValidation.cs:110-128`), їх теж треба підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`
- **Очікувано:** після вибору «Рубін» під полем показано «Місткість: 4 осіб».
- **Фактично:** під полем рендериться чип кімнати й текст «· місткість: 4 осіб»: слово з малої літери, перед ним крапка-роздільник і назва кімнати. Значення місткості правильне, текст підказки з очікуваним не збігається.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для `foo` = `"bar"`.
- **Фактично:** невідоме поле `foo` відхиляється під час десеріалізації зі статусом 400. помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для `title` = `{"text": "Planning"}`.
- **Фактично:** об’єкт у `title` відхиляється під час десеріалізації зі статусом 400. помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для `attendeeCount` = `4.5`.
- **Фактично:** дробовий `attendeeCount` відхиляється під час десеріалізації зі статусом 400. помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe`
- **Очікувано:** `400`, `code` = `"INVALID_REQUEST"` для додаткового поля `id`.
- **Фактично:** ключ `id`, якого немає в моделі запиту відхиляється під час десеріалізації зі статусом 400. помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:8-30` @ `80200fe`
- **Очікувано:** D1 і D2 → `400 INVALID_REQUEST`.
- **Фактично:** оператор у `title` (D1) і ключ `$set` (D2) відхиляється під час десеріалізації зі статусом 400. помилку десеріалізації перехоплює `JsonRequestExceptionHandler` і повертає `INVALID_REQUEST` (`JsonRequestExceptionHandler.cs:18-30`), але лише якщо фреймворк кидає виняток. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням він увімкнений тільки в `Development`. В інших середовищах відповідь буде `400` з порожнім тілом, без `code`. TC не вказує `ASPNETCORE_ENVIRONMENT`, тому розбіжність вважається можливою. Локальний запуск (`docker-compose.yml`, `launchSettings.json`) використовує `Development`, там очікування має виконатися. У runtime: зафіксувати середовище й перевірити тіло відповіді.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe`
- **Очікувано:** D1–D3 → не `2xx`.
- **Фактично:** проблемний набір D2 (`attendeeCount` = `"4"`): `Program.cs:14-17` не змінює `NumberHandling`, тож діють веб-налаштування ASP.NET Core (`JsonSerializerDefaults.Web`), які дозволяють читати числа з рядків. Рядок `"4"` стане числом 4 в `AttendeeCount` (`CreateBookingRequest.cs:14`). Запит пройде валідацію й поверне `201`. D1 (`title` = `123`) і D3 (`title` = масив) відхиляються десеріалізатором.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`
- **Очікувано:** D1–D3: кількість документів = N.
- **Фактично:** проблемний набір D2 (`attendeeCount` = `"4"`): `Program.cs:14-17` не змінює `NumberHandling`, тож діють веб-налаштування ASP.NET Core (`JsonSerializerDefaults.Web`), які дозволяють читати числа з рядків. Рядок `"4"` стане числом 4 в `AttendeeCount` (`CreateBookingRequest.cs:14`). Документ буде створено, кількість стане N+1. D1 і D3 до вставки не доходять.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` @ `80200fe`
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилки з `fieldErrors` пишеться лише `booking create failed owner={OwnerId} fields={Fields}`, де `Fields` — кількість полів (`CreateBookingService.cs:101-104`). Код `TITLE_REQUIRED` у запис не потрапляє, причину відмови з логу не визначити.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`
- **Очікувано:** підказка «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».
- **Фактично:** у тексті підказки «до 3 активних броней» замість «до 5»; решта тексту збігається.

### RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` — секція `Booking` прив’язана до `BookingOptions`; години, тривалість, горизонт і ліміт у перевірках беруться з `options`. D1: 09:00 раніше за 10:00 → `OUTSIDE_OFFICE_HOURS`; D2: 180 хв понад 120 → `INVALID_TIME_RANGE`; D3: 2030-11-20 пізніше за 2030-11-19 → `OUTSIDE_BOOKING_WINDOW`; D4: 3 активні при ліміті 3 → `ACTIVE_BOOKING_LIMIT`.
- **Чому статичного аналізу недостатньо:** застосування зміненого конфігу й відповідь сервера проявляються лише при виконанні. Сервіс читає `IOptions` (`CreateBookingService.cs:11`), який не оновлюється на льоту, тому після зміни конфігу потрібен перезапуск бекенда.
- **Перевірити в runtime:** для D1–D4 після зміни конфігу й перезапуску бекенда код відповіді та `code` відповідають набору.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній (D1) або не-UUID (D2) `roomId` → `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** для D1 і D2 код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — для D1 і D2 метод завершується до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** для D1 і D2 кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` @ `80200fe` — `Description` nullable; відсутній ключ дає `null` і не створює помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без `description` повертає `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `attendeeCount` → `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без `attendeeCount` повертає не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за відсутнього `attendeeCount` метод завершується до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `date` → `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без `date` повертає не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за відсутнього `date` метод завершується до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `startTime` → `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без `startTime` повертає не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за відсутнього `startTime` метод завершується до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `endTime` → `INVALID_REQUEST` зі статусом 400.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без `endTime` повертає не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — за відсутнього `endTime` метод завершується до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` — `Location` будується з `booking.Id`; у `BookingResponse` є всі 16 полів, поля `_id` немає; поля скасування = `null`; відповідь будується з того самого об’єкта, що записується в БД.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; `Location` = `/api/bookings/{id}`; склад полів, `null` у полях скасування; збіг значень тіла з документом (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1, REQ-6.4.2, REQ-6.6).
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).
- **Ризик поза умовами TC:** `createdAt`/`updatedAt` у відповіді беруться з об’єкта в пам’яті (`CreateBookingService.cs:74-95`) з точністю до 100 нс, а BSON Date зберігає мілісекунди. За часу `08:00:00.000` із TC різниці немає; на реальному годиннику відповідь міститиме зайві дробові розряди, яких немає в документі. У runtime: порівняти `createdAt` відповіді й `CreatedAt` документа.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — 10:00–11:00 `Europe/Warsaw` 2030-11-05 → 09:00–10:00 UTC; у відповіді `DateTimeKind.Utc`, що серіалізується із `Z`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:21-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` @ `80200fe` — тіло `201` формується лише з нового документа; дані бронювання X у відповідь не потрапляють.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` та `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — ендпоінт має `RequireAuthorization()`; cookie-схема замість редіректу повертає 401 `UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без автентифікації повертає `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:маршрут /bookings` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — маршрут `/bookings` загорнутий у `RequireAuth`, який без користувача рендерить `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** перенаправлення залежить від стану сесії й роботи роутера в браузері.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії веде на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54-66` + `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:LoginAsync` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — `ownerId` береться з claim `NameIdentifier`, записаного при вході; ролі не перевіряються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; `ownerId` = ідентифікатор користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:29-40` + `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — список форми = `GET /api/rooms`, який фільтрує `IsActive`. D1: активна R потрапляє у вибірку; D2: неактивна N — ні.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** D1: «Сапфір» є в списку; D2: «Опал» відсутній.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` — кімната читається з БД під час кожного `POST`; неактивна → 422 `ROOM_INACTIVE`. Форма надсилає запит за раніше завантаженим списком.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** після деактивації кімнати R `POST /api/bookings` повертає `422 ROOM_INACTIVE`.
- **Імена в БД:** Поля кімнати в `rooms`: `_id`, `Name`, `Capacity`, `IsActive`, `Color` (`RoomDocument.cs:7-17`).

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` — кімнату не знайдено → 404 `ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `404 ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — `IsActive` = false → 422 `ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25` @ `80200fe` — застосовується лише `Trim()`, внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома внутрішніми пробілами.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — у документ записується результат `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — ліміт 100, відхиляється лише довжина понад ліміт: D1 (100) проходить, D2 (101) → `TITLE_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` @ `80200fe` — `null` або відсутній ключ (D3, D4) і порожній після `Trim()` рядок (D1, D2) → `TITLE_REQUIRED` зі статусом 422; структурна перевірка `title` не торкається.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1–D4 → `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` @ `80200fe` — порожня назва (D1) і назва з пробілів (D2) зупиняють надсилання на клієнті; сервер теж відхилив би такий запит.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** D1 і D2: після «Забронювати» кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — `Trim()` виконується до перевірки ліміту 1000: D1 і D3 проходять, D2 (1001) → `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 DESCRIPTION_TOO_LONG`; D3 → `201`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — порожній рядок (D1), пробіли (D2) і `null` (D3) нормалізуються в `null`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** D1–D3: `description` документа = `null`.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис проходить лише `Trim()`, без санітизації чи розбору розмітки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 і D2: `201`, `description` у відповіді без змін (порівнювати розібране JSON-значення: кутові дужки можуть бути екрановані як `\u003C`/`\u003E`).

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` @ `80200fe` — у документ записується опис після `Trim()` без перетворень.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** D1 і D2: `description` документа без змін.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — значення менше 1 → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` @ `80200fe` — 9 понад місткість 8 → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-51` + `frontend/src/features/bookings/createValidation.ts:40-45` @ `80200fe` — клієнт звіряє 6 із раніше завантаженою місткістю 8 і надсилає запит; сервер заново читає кімнату й порівнює з 4 → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** після зменшення місткості до 4 `POST /api/bookings` повертає `422 CAPACITY_EXCEEDED`.
- **Імена в БД:** Поля кімнати в `rooms`: `_id`, `Name`, `Capacity`, `IsActive`, `Color` (`RoomDocument.cs:7-17`).

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — обидві межі включні: D1 (1) і D2 (8 за місткості 8) не дають помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — обидва часи беруться для однієї `date`; тривалість від’ємна → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — 10:00–11:00 літнього часу `Europe/Warsaw` → 08:00–09:00 UTC.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — у документ записуються ті самі UTC-моменти: 08:00Z і 09:00Z.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** у документі `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` — строгий розбір `yyyy-MM-dd` і `HH:mm`: D1, D2 → помилка `date`; D3, D4 → `startTime`; D5, D6 → `endTime`; усі зі статусом 400 і `INVALID_REQUEST`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1–D6 → `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `frontend/src/features/bookings/officeFormat.ts:30-32` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` @ `80200fe` — форма надсилає введені `date`, `startTime`, `endTime` як рядки без перетворення поясів; у UTC їх переводить сервер за `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** за поясу пристрою `America/New_York` у документі `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` + `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` — кожен час перевіряється на кратність кроку 15: D1 (10:05, 11:05) і D2 (11:10) → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 і D2 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — нульова тривалість → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — межі 30 і 240 включні: D1 (30) і D3 (240) проходять, D2 (15) і D4 (255) → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1, D3 → `201`; D2, D4 → `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — початок 09:00 дорівнює відкриттю й не відхиляється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** 09:00–10:00 → `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` + `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — кінець 18:00 дорівнює закриттю й не відхиляється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** 17:00–18:00 → `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` — інтервал 30 хв коректний; початок о 18:00 (не раніше закриття) → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** 18:00–18:30 → `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — D1 (субота) і D2 (неділя) → `OUTSIDE_OFFICE_HOURS`; D3 і D4 (будні) проходять; D5 (08:45) і D6 (18:15) поза годинами → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1, D2, D5, D6 → `422 OUTSIDE_OFFICE_HOURS`; D3, D4 → `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/appsettings.json:20` @ `80200fe` — відхиляється лише старт раніше за now + 30 хв. D1: 08:30:00Z дорівнює межі → проходить; D2: межа 08:30:01Z → `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** порівняння враховує частки секунди (`BookingCreateValidation.cs:258-259`). Якщо годинник тестового середовища не зафіксований і встигне піти далі `08:00:00.000`, D1 отримає `422`. У runtime: зафіксувати час на `08:00:00.000` або звірити фактичний серверний час запиту.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:21` @ `80200fe` — максимальна дата = офісна дата моменту now + 30 днів, включно. D1: межа 2030-12-05 → проходить; D2: 2030-12-06 пізніше → `OUTSIDE_BOOKING_WINDOW`; D3: 23:30Z відповідає офісній даті 2030-11-06, межа 2030-12-06 → проходить.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1, D3 → `201`; D2 → `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** 30 діб додаються до UTC-моменту, а не до офісної дати (`BookingCreateValidation.cs:265`). Якщо в межах горизонту закінчується літній час, а запит надіслано між 00:00 і 01:00 за Варшавою, межа зсувається на день раніше. Приклад: серверний час `2030-10-10T22:30:00Z` (офісна дата 2030-10-11) дає межу 2030-11-09 замість 2030-11-10. Дати з TC цього не зачіпають.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно рахується від серверного `TimeProvider`; клієнт перевіряє лише заповненість дати й часу. Старт 08:15Z раніше за межу 08:30Z → `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** за годинника пристрою `2030-11-05T07:00:00Z` `POST /api/bookings` повертає `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` — відхилення за серверним часом відбувається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` @ `80200fe` — умови перетину строгі, тож дотик меж (D1: 11:00, D2: 10:00) не є перетином.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 і D2 → `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` @ `80200fe` — перетин шукається лише за тим самим `RoomId`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** той самий інтервал у кімнаті Q → `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-59` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — перетин шукається незалежно від власника; для D1 (чуже X) і D2 (власне X, 1 активна при ліміті 3) → 409 `ROOM_UNAVAILABLE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1 і D2 → `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:41-43` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe` — активні бронювання рахуються лише за `OwnerId` користувача сесії.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** за 5 активних у користувача B запит користувача A повертає `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Id` — серверний `Guid`; `OwnerId` із сесії; `TimeZone` з конфігу (`Europe/Warsaw`); `Status` = `Confirmed`; `Version` = 1; `CreatedAt` і `UpdatedAt` з одного `stamp`; `CancelledAt` = `null`; часові поля мають тип `DateTime`; одна вставка на запит.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** кількість N+1; UUID `id` збігається з відповіддю; `ownerId`, `timeZone`, `status`, `version`, `cancelledAt`; `createdAt` = `updatedAt`; тип BSON Date (REQ-19.2.1, REQ-19.5.1, REQ-19.6.1, REQ-19.7.1, REQ-19.8.1, REQ-19.9.1, REQ-19.10.1, REQ-19.12).
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-72` @ `80200fe` — D1 (`TITLE_REQUIRED`) і D2 (`ROOM_UNAVAILABLE`) повертаються до `InsertAsync` (`CreateBookingService.cs:94`).
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** D1: `422 TITLE_REQUIRED`; D2: `409 ROOM_UNAVAILABLE`; кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` + `frontend/src/features/bookings/CreateBookingModal.tsx:200-241` @ `80200fe` — клієнтська валідація дає помилку для `title` (D1), `description` (D2) і `attendeeCount` (D3), кожна виводиться через `FieldError` свого поля.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** D1: помилка біля «Назва зустрічі»; D2: біля «Опис»; D3: біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` — авторизація спрацьовує в middleware до розбору тіла, тому невідоме поле не впливає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит без автентифікації з `foo` → `401`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` @ `80200fe` — відповідь 409 містить лише сталі `code`, `message` і `fieldErrors.startTime`; даних бронювання X немає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — тіло — `ApiErrorResponse` з `code`, `message`, `fieldErrors`; для порожньої назви `code` = `TITLE_REQUIRED`, `fieldErrors.title` заповнено.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** `422`; тіло містить `code` = `"TITLE_REQUIRED"`, `message`, `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47` + `frontend/src/pages/BookingsPage.tsx:85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79` @ `80200fe` — клік по кнопці ставить `formOpen` = true, і модалка «Нове бронювання» рендериться.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** клік по «+ Нове бронювання» відкриває форму. Для пошуку кнопки врахувати: у коді стоїть повноширинний плюс «＋» (U+FF0B), а не «+».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:91-95` + `frontend/src/features/bookings/CreateBookingModal.tsx:114` @ `80200fe` — після успішної відповіді `onCreated` закриває форму й показує «Бронювання створено ✓» на 3,2 с.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження показано (REQ-22.2.1).

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36` + `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` — створене бронювання додається на початок списку зі стану сторінки без перезавантаження. Запиту списку броней у цій ревізії немає, він очікується з `RB-16`.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** після імплементації `RB-16` нове бронювання з’являється у «Мої бронювання» без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75` + `frontend/src/features/bookings/CreateBookingModal.tsx:115-129` @ `80200fe` — значення форми скидаються лише при відкритті; обробка помилки змінює тільки повідомлення та `pending`.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** після `409 ROOM_UNAVAILABLE` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101` + `frontend/src/features/bookings/CreateBookingModal.tsx:127-129` + `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` — `pending` вмикається перед запитом, вимикається у `finally`; кнопка має `disabled` за `pending`.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від дій користувача й рендеру, по коду не підтверджується.
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді. На час запиту її текст змінюється на «Бронюю…», тому шукати кнопку не за текстом.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` — невідоме поле `foo` — помилка десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` — об’єкт у `title` — помилка десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` — дробовий `attendeeCount` — помилка десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` — ключ `id`, якого немає в моделі запиту — помилка десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` — оператор у `title` (D1) і ключ `$set` (D2) — помилка десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** відсутність запису підтверджується лише підрахунком документів після виконання запиту.
- **Перевірити в runtime:** D1 і D2: кількість документів = N.
- **Імена в БД:** Підрахунок виконувати в колекції `bookings`; фактичні імена полів — PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status`), ідентифікатор — `_id`.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — `title` і `description` проходять лише `Trim()`; рядки з HTML чи операторами не розбираються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** D1–D3: `201`, значення поля у відповіді без змін (порівнювати розібране JSON-значення).

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` @ `80200fe` — значення записуються типізованим документом через `InsertOneAsync` як рядки, без побудови запиту з тексту.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** D1–D3: значення поля в документі без змін.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` — назва обрізається до `Planning meeting`; 10:00–11:00 за Варшавою → 09:00Z–10:00Z.
- **Чому статичного аналізу недостатньо:** фактичний запис у MongoDB і вміст збереженого документа проявляються лише при виконанні.
- **Перевірити в runtime:** у документі `title` = `"Planning meeting"`, `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.
- **Імена в БД:** Поля документа в БД: `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`, `CancelledAt`, `CancelledBy`, `CancellationReason` (`BookingDocument.cs:7-38`; перейменування в мапінгу немає).

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141` @ `80200fe` — для даних прикладу всі перевірки проходять: 4 з 8 місць, старт 09:00Z пізніше за межу 08:30Z, 0 активних бронювань.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло залежать від виконання запиту (middleware, зв’язок із MongoDB, доставка по мережі), читанням коду не підтверджуються.
- **Перевірити в runtime:** запит прикладу → `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — опція формується як «назва · місткість місць»; для «Рубін» із місткістю 4 — «Рубін · 4 місць».
- **Чому статичного аналізу недостатньо:** список будується з відповіді `GET /api/rooms`, показ опції — рендер.
- **Перевірити в runtime:** у полі «Кімната» є опція «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — «Скасувати» — сталий текст; «Забронювати» показується, коли запит не виконується, інакше «Бронюю…».
- **Чому статичного аналізу недостатньо:** текст кнопки надсилання залежить від стану `pending`, показ — рендер.
- **Перевірити в runtime:** у відкритій формі є кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:AddOpenApiDocumentation` @ `80200fe` — для операції задано summary, схему запиту, `BookingResponse` для 201 і `ApiErrorResponse` для 400, 401, 404, 409, 422; вимогу автентифікації додає operation transformer.
- **Чому статичного аналізу недостатньо:** показ у Scalar — рендер стороннього UI зі згенерованої специфікації.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно summary, схеми, автентифікацію та всі п’ять кодів помилок зі спільною схемою. Scalar підключається лише в `Development` (`OpenApiExtensions.cs`, `MapOpenApiDocumentation`).

## Підсумки тестування коду:

### Підсумок проходження

| Статус | Тест-кейси (TC-REQ) | Структурні (REQ) | Усього |
| --- | ---: | ---: | ---: |
| PASS | 0 | 5 | 5 |
| FAIL | 20 | 1 | 21 |
| RUNTIME | 75 | 3 | 78 |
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
