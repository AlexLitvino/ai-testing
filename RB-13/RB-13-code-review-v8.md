# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API] · Додатково покриває: REQ-6.2.2 [API] · Додатково покриває: REQ-6.4.1 [API] · Додатково покриває: REQ-6.4.2 [API] · Додатково покриває: REQ-6.6 [API] | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54,63-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65,187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:81,94` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83,94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:17-19` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-54` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB] · Додатково покриває: REQ-19.5.1 [DB] · Додатково покриває: REQ-19.6.1 [DB] · Додатково покриває: REQ-19.7.1 [DB] · Додатково покриває: REQ-19.8.1 [DB] · Додатково покриває: REQ-19.9.1 [DB] · Додатково покриває: REQ-19.10.1 [DB] · Додатково покриває: REQ-19.12 [DB] | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72,94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/createValidation.ts:23-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,207,229,239` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` + `frontend/src/features/bookings/RoomChip.tsx:7-20` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:45-47,85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79,133-134` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:103-114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `frontend/src/pages/BookingsPage.tsx:31-36,57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:14-16` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:151-158` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:214-228` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `frontend/src/features/bookings/CreateBookingModal.tsx:137-151` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` @ `80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | PASS | [API] | `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` @ `80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`.
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней» (крок 2).
- **Фактично:** текст підказки жорстко заданий у JSX: `Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней`. Форма не отримує параметрів розкладу з сервера, тому після зміни конфігу години й тривалість у підказці лишаться старими.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11,19` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:197-270` @ `80200fe`.
- **Очікувано:** одразу після зміни параметра в конфігу (крок 1) запит дає `422 OUTSIDE_OFFICE_HOURS` (D1), `422 INVALID_TIME_RANGE` (D2), `422 OUTSIDE_BOOKING_WINDOW` (D3), `422 ACTIVE_BOOKING_LIMIT` (D4).
- **Фактично:** параметри справді конфігуровані, а гілки для D1–D4 дають потрібні коди. Але сервіс читає їх через `IOptions`: значення обчислюється один раз і кешується до перезапуску застосунку. Кроку перезапуску в TC немає, тож без нього D1–D3 за вихідних 09:00–18:00 / 240 хв / 30 днів пройшли б валідацію (`201`). D4 збігається з вихідним лімітом 3, тому від перезапуску не залежить. У runtime перевірити набори без перезапуску та після нього.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** `201` для `ownerId` = рядок (D1), число (D2), `null` (D3), об’єкт (D4), масив (D5).
- **Фактично:** `CreateBookingRequest` не має поля `OwnerId`, але має `JsonUnmappedMemberHandling.Disallow` (те саме задано глобально в `Program.cs:14-17`). Тому ключ `ownerId` з будь-яким значенням ламає десеріалізацію, і запит отримує `400` ще до обробника. Винятку для `ownerId` немає, розбіжні всі набори D1–D5.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** запит із чужим `ownerId` створює бронювання, у відповіді `ownerId` = користувач A.
- **Фактично:** `CreateBookingRequest` не має поля `OwnerId`, але має `JsonUnmappedMemberHandling.Disallow` (те саме задано глобально в `Program.cs:14-17`). Тому ключ `ownerId` з будь-яким значенням ламає десеріалізацію, і запит отримує `400` ще до обробника. Відповіді з бронюванням не буде. Сам власник у коді береться із сесії (`BookingFeatureExtensions.cs:54`), але до цього шляху запит не доходить.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** `201`, у документі `ownerId` = користувач A.
- **Фактично:** `CreateBookingRequest` не має поля `OwnerId`, але має `JsonUnmappedMemberHandling.Disallow` (те саме задано глобально в `Program.cs:14-17`). Тому ключ `ownerId` з будь-яким значенням ламає десеріалізацію, і запит отримує `400` ще до обробника. Документ не створюється, тож крок 2 нездійсненний. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального обмеження (це прямо визнає коментар `BookingStore.cs:46`). Обидва запити можуть пройти перевірку до першої вставки. Тоді обидва отримають `201`. Гонка проявляється не щоразу, тому потрібні повторні паралельні прогони.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ кімнати R на 12:00–13:00.
- **Фактично:** перевірка `HasOverlapAsync` і `InsertAsync` — окремі операції без транзакції, блокування чи унікального обмеження (це прямо визнає коментар `BookingStore.cs:46`). Обидва запити можуть пройти перевірку до першої вставки. Тоді в колекції буде два документи на один слот. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`.
- **Очікувано:** за 4 активних бронювань рівно один із двох паралельних запитів отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт дорівнює 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), перевірка — `activeCount >= 3`. За 4 активних обидва запити отримають `422`. Навіть з лімітом 5 підрахунок і вставка не атомарні (`CreateBookingService.cs:53,94`), тож паралельні запити на різні кімнати могли б обидва отримати `201`.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`.
- **Очікувано:** після двох паралельних запитів у користувача A рівно 5 активних confirmed-бронювань.
- **Фактично:** ліміт дорівнює 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), перевірка — `activeCount >= 3`. Обидва запити відхиляються, у БД лишиться 4 документи. Навіть з лімітом 5 через неатомарні підрахунок і вставку можливі 6. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` @ `80200fe`.
- **Очікувано:** D1: за 4 активних бронювань — `201`; D2: за 5 — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** ліміт дорівнює 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), перевірка — `activeCount >= 3`. D1 отримає `422 ACTIVE_BOOKING_LIMIT` замість `201`. D2 збігається з очікуванням, його відповідь підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` @ `80200fe`.
- **Очікувано:** D1: бронювання триває — `422 ACTIVE_BOOKING_LIMIT`; D2: одне з п’яти завершилося — `201`.
- **Фактично:** ліміт дорівнює 3, а не 5 (`BookingOptions.cs:23`, `appsettings.json:25`), перевірка — `activeCount >= 3`. У D2 завершене бронювання правильно не рахується (`EndAt > nowUtc`), але лишається 4 активних, що ≥ 3, тож відповідь буде `422` замість `201`. D1 збігається з очікуванням, його відповідь підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` @ `80200fe`.
- **Очікувано:** D1: `400 INVALID_REQUEST`; D2–D10 — перша помилка за порядком перевірок.
- **Фактично:** розбіжний D1 (невідоме поле `foo`): `400` гарантовано, а `code` — ні. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним. Порядок для D2–D10 відповідає очікуванню: 404 → `ROOM_INACTIVE` → title → description → attendeeCount → інтервал → години → вікно → ліміт → перетин (`code ??=` зберігає першу помилку). У D10 5 активних бронювань перевищують і чинний ліміт 3. Відповіді D2–D10 підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` + `frontend/src/features/bookings/RoomChip.tsx:7-20` @ `80200fe`.
- **Очікувано:** після вибору «Рубін» під полем показано «Місткість: 4 осіб».
- **Фактично:** під полем рендериться мітка з назвою кімнати та текст `· місткість: 4 осіб`, тобто «Рубін · місткість: 4 осіб»: з малої літери та з додатковими назвою й розділювачем. Значення місткості правильне.

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Невідоме поле `foo` заборонене через `JsonUnmappedMemberHandling.Disallow`. Статус `400` код забезпечує, а `code` — не завжди. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Об’єкт не десеріалізується в `string? Title`. Статус `400` код забезпечує, а `code` — не завжди. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** `4.5` не десеріалізується в `int? AttendeeCount`. Статус `400` код забезпечує, а `code` — не завжди. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`.
- **Очікувано:** `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Поля `id` у контракті немає, тож спрацьовує `Disallow`. Статус `400` код забезпечує, а `code` — не завжди. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-19` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:26-30` @ `80200fe`.
- **Очікувано:** D1, D2: `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** Об’єкт `{"$ne": null}` не десеріалізується в `string? Title` (D1), а ключ `$set` — невідоме поле (D2). Статус `400` код забезпечує, а `code` — не завжди. У мінімальному API некоректне тіло спричиняє виняток, лише коли `RouteHandlerOptions.ThrowOnBadRequest` = `true`; за замовчуванням це так тільки в `Development`, а код проєкту опцію не задає. Тоді `JsonRequestExceptionHandler` повертає `400` з `INVALID_REQUEST`. В інших середовищах фреймворк сам ставить `400` без винятку, обробник не викликається, і `code` у відповіді не буде. TC середовища не задає. У runtime перевірити тіло відповіді в `Development` і поза ним.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe`.
- **Очікувано:** не-`2xx` для `title` = `123` (D1), `attendeeCount` = `"4"` (D2), `title` = `["Planning"]` (D3).
- **Фактично:** D2: `attendeeCount` = `"4"` буде прийнято. HTTP JSON-опції ASP.NET Core використовують Web-дефолти з `NumberHandling = AllowReadingFromString`, а `Program.cs:14-17` змінює лише `UnmappedMemberHandling`. Рядок `"4"` стає числом 4, решта запиту валідна, тож відповідь — `201`. D1 і D3 не десеріалізуються в `string?` і отримують `400`; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** для D1–D3 кількість документів дорівнює N.
- **Фактично:** D2: `attendeeCount` = `"4"` буде прийнято. HTTP JSON-опції ASP.NET Core використовують Web-дефолти з `NumberHandling = AllowReadingFromString`, а `Program.cs:14-17` змінює лише `UnmappedMemberHandling`. Рядок `"4"` стає числом 4, решта запиту валідна, тож документ буде вставлено, і кількість стане N+1. Для D1 і D3 вставка не досягається; підтвердити в runtime.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:98-108` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:151-158` @ `80200fe`.
- **Очікувано:** на сервері є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилок із `FieldErrors` `LogRejected` пише тільки `booking create failed owner={OwnerId} fields={Fields}`, де `Fields` — кількість полів. Код `TITLE_REQUIRED` чи інша причина в запис не потрапляють. Маркер `⚠ неузгоджено` лишається.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` + `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`.
- **Очікувано:** підказка «… · до 5 активних броней».
- **Фактично:** у JSX жорстко задано `до 3 активних броней`; решта тексту збігається. Ліміт у конфігу теж 3.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній або непридатний для `Guid.TryParse` `roomId` дає помилку структури (D1, D2). Обробник повертає `400 INVALID_REQUEST` до пошуку кімнати й до вставки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `roomId` (D1) та з `"not-a-uuid"` (D2) отримує не-`2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` — відсутній або непридатний для `Guid.TryParse` `roomId` дає помилку структури (D1, D2). Метод завершується на рядку 24, `InsertAsync` (рядок 94) не досягається.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `roomId` (D1) та з `"not-a-uuid"` (D2) кількість документів у `bookings` дорівнює N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:95` @ `80200fe` — `Description` nullable і без вимоги обов’язковості; відсутній ключ дає `null` без помилки, далі шлях до `201`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `description` повертає `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — `AttendeeCount` має тип `int?`; `null` дає помилку `Required.` Обробник повертає `400 INVALID_REQUEST` до пошуку кімнати й до вставки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `attendeeCount` отримує не-`2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` — `AttendeeCount` має тип `int?`; `null` дає помилку `Required.` Метод завершується на рядку 24, `InsertAsync` (рядок 94) не досягається.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `attendeeCount` кількість документів у `bookings` дорівнює N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — порожня `Date` дає помилку `Required.` Обробник повертає `400 INVALID_REQUEST` до пошуку кімнати й до вставки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `date` отримує не-`2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` — порожня `Date` дає помилку `Required.` Метод завершується на рядку 24, `InsertAsync` (рядок 94) не досягається.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `date` кількість документів у `bookings` дорівнює N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — порожній `StartTime` дає помилку `Required.` Обробник повертає `400 INVALID_REQUEST` до пошуку кімнати й до вставки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `startTime` отримує не-`2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` — порожній `StartTime` дає помилку `Required.` Метод завершується на рядку 24, `InsertAsync` (рядок 94) не досягається.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `startTime` кількість документів у `bookings` дорівнює N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — порожній `EndTime` дає помилку `Required.` Обробник повертає `400 INVALID_REQUEST` до пошуку кімнати й до вставки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без `endTime` отримує не-`2xx` (за кодом — `400 INVALID_REQUEST`).

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41,43-46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25,94` @ `80200fe` — порожній `EndTime` дає помилку `Required.` Метод завершується на рядку 24, `InsertAsync` (рядок 94) не досягається.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту без `endTime` кількість документів у `bookings` дорівнює N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-37` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Location` будується з `booking.Id`; `BookingResponse` має всі 16 полів, серед них `id` і немає `_id`; поля скасування `null`; відповідь і документ будуються з одного об’єкта `booking`. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. Збіг із документом (REQ-6.6) залежить від запису в MongoDB. **Ризик поза умовами TC:** `CreatedAt`/`UpdatedAt` у відповіді беруться з пам’яті з точністю 100 нс, а BSON Date зберігає мілісекунди. За зафіксованого `08:00:00.000` різниці немає; за реального годинника відповідь може мати до 7 знаків дробової частини, а документ — 3. Помітити можна порівнянням цих полів у відповіді та документі.
- **Перевірити в runtime:** `201`; `Location` = `/api/bookings/{id}`; склад полів (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1); `null` у полях скасування (REQ-6.4.2); рівність 13 полів відповіді й документа (REQ-6.6).

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — локальний час Варшави конвертується в UTC, а `DateTimeKind.Utc` серіалізується із суфіксом `Z`; 10:00–11:00 взимку = 09:00Z–10:00Z.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62` @ `80200fe` — відповідь будується тільки з нового документа; `HasOverlapAsync` повертає `bool`, дані бронювання X у відповідь не потрапляють. Інтервал 14:00–15:00 з X не перетинається.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title` і `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` @ `80200fe` — маршрут має `RequireAuthorization()`; `OnRedirectToLogin` замінено на `401 UNAUTHENTICATED`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** запит без cookie сесії повертає `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24` + `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — `/bookings` загорнуто в `RequireAuth`; без користувача рендериться `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** пряме відкриття `/bookings` без сесії переводить на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54,63-66` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77` @ `80200fe` — `ownerId` береться з claim `NameIdentifier`, який `LoginService` записує з `user.Id`; ролі не перевіряються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; `ownerId` дорівнює ідентифікатору користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` + `frontend/src/features/bookings/CreateBookingModal.tsx:55-65,187-191` @ `80200fe` — `GET /api/rooms` фільтрує за `IsActive`, форма рендерить саме цей список (D1 — є, D2 — немає). Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться. Дані кімнат надходять під час виконання.
- **Перевірити в runtime:** «Сапфір» є в списку, «Опал» — немає.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-43` @ `80200fe` — сервер заново читає кімнату під час збереження і для `IsActive = false` повертає `422 ROOM_INACTIVE`; клієнт свого стану кімнати перед надсиланням не звіряє, тому запит піде. Поле в БД зветься `IsActive`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** після деактивації кімнати R «Забронювати» дає `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33` + `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` — `FindByIdAsync` повертає `null` → `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — `!room.IsActive` → `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — `Trim()` прибирає лише крайні пробіли, внутрішні не змінюються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"` із трьома внутрішніми пробілами.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79,94` @ `80200fe` — у документ іде той самий обрізаний лише з країв `title`. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `Title` документа = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:25` @ `80200fe` — помилка лише за довжини понад 100: D1 (100) проходить, D2 (101) дає `TITLE_TOO_LONG`. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51` @ `80200fe` — `null` (D3, D4) і порожній після `Trim()` рядок (D1, D2) дають `TITLE_REQUIRED`; `ValidateStructure` поле `title` не перевіряє, тому `400` не виникає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1–D4 — `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — клієнт обрізає назву, для порожньої (D1) і пробільної (D2) записує помилку й виходить до `createBooking`. Сервер має таку саму перевірку.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** для D1 і D2 кількість документів дорівнює N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:27` @ `80200fe` — довжина рахується після `Trim()`: D1 (1000) і D3 (1000 після обрізання) проходять, D2 (1001) дає `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1, D3 — `201`; D2 — `422 DESCRIPTION_TOO_LONG`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` — `""`, пробіли та `null` нормалізуються в `null`; поле записується в документ зі значенням `null`. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** для D1–D3 `Description` = `null`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — крім `Trim()` і перевірки довжини, опис не перетворюється (D1, D2).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; `description` дорівнює надісланому рядку.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80,94` @ `80200fe` — опис іде в документ як звичайний рядок без перетворень (D1, D2). Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `Description` документа дорівнює надісланому рядку.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — `0 < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` @ `80200fe` — `9 > 8` → `CAPACITY_EXCEEDED`; місткість береться зі знайденої кімнати.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27,46` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124` + `frontend/src/features/bookings/CreateBookingModal.tsx:81,94` @ `80200fe` — клієнт перевіряє 6 проти завантаженої раніше місткості 8 і надсилає запит; сервер перечитує кімнату й порівнює з новою місткістю 4. Поле в БД зветься `Capacity`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — 1 (D1) і 8 (D2) не потрапляють у жодну гілку помилки.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1, D2 — `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-47` @ `80200fe` — обидва часи прив’язані до однієї `date`; тривалість −60 хв → `INVALID_TIME_RANGE`, перенесення на наступну добу немає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — `ConvertTimeToUtc` враховує літній час Варшави (+02:00): 10:00–11:00 → 08:00Z–09:00Z; 2030-07-02 — вівторок у межах вікна.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83,94` @ `80200fe` — у документ записуються ті самі UTC-значення. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `StartAt` = `2030-07-02T08:00:00Z`, `EndAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84` @ `80200fe` — строгий розбір `yyyy-MM-dd` і `HH:mm` відхиляє D1–D6; помилку з кодом `INVALID_REQUEST` формує сам сервіс (`CreateBookingService.cs:20-25`).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1–D6 — `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — форма надсилає дату й час рядками без перетворення за поясом пристрою; у UTC їх переводить сервер за `Europe/Warsaw`. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується. Поведінка полів дати й часу залежить від браузера.
- **Перевірити в runtime:** `StartAt` = `2030-11-06T09:00:00Z`, `EndAt` = `2030-11-06T10:00:00Z` за поясу `America/New_York`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212` @ `80200fe` — `10:05`/`11:05` (D1) і `11:10` (D2) не кратні 15 → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1, D2 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` @ `80200fe` — `duration <= 0` → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-219` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:17-19` @ `80200fe` — межі включні: 30 (D1) і 240 (D3) проходять, 15 (D2) і 255 (D4) дають помилку.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1, D3 — `201`; D2, D4 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` — `startMin < open` хибне для 09:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` — `endMin > close` хибне для 18:00.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245` @ `80200fe` — для 18:00–18:30 інтервал коректний, але `endMin > close` і `startMin >= close` → `OUTSIDE_OFFICE_HOURS`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота (D1) і неділя (D2) відхиляються за днем тижня; п’ятниця (D3) і понеділок (D4) проходять; 08:45 (D5) і 18:15 (D6) — поза годинами.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** D1, D2, D5, D6 — `422 OUTSIDE_OFFICE_HOURS`; D3, D4 — `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` — помилка лише за `startAt < now + 30 хв`: D1 (рівно 30 хв) проходить, D2 (на 1 с менше) відхиляється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. **Ризик поза умовами TC:** `now` не округлюється. За годинника, що йде, запит у 08:00:00.001 на 09:30 уже дасть `422`; помітити можна повтором D1 без фіксації часу.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` — остання дата = офісна дата моменту `now + 30 діб`: для D1, D2 це 2030-12-05, для D3 — 2030-12-06. Тому D1 і D3 проходять, D2 відхиляється.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. **Ризик поза умовами TC:** 30 діб додаються в UTC, а не до офісної дати. З переходом на літній час усередині горизонту запит між 23:00 і 24:00 за Варшавою дозволить 31-й день, а з переходом на зимовий — між 00:00 і 01:00 не дозволить 30-й. Помітити можна запитом у ці години за 30 днів, що охоплюють переведення годинника.
- **Перевірити в runtime:** D1, D3 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` + `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — клієнт вікно бронювання не перевіряє; сервер бере час із `TimeProvider`: 09:15 раніше за 09:30 → `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** за годинника пристрою 07:00Z відповідь — `422 OUTSIDE_BOOKING_WINDOW`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51,94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263` @ `80200fe` — відмова за серверним часом повертається до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів дорівнює N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — обидві умови перетину (`StartAt` раніше за новий `endAt`, `EndAt` пізніше за новий `startAt`) строгі, тож 11:00–12:00 (D1) і 09:00–10:00 (D2) з X не перетинаються.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. Запит виконує MongoDB.
- **Перевірити в runtime:** D1, D2 — `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — фільтр містить `RoomId == roomId`, тому X у кімнаті R не впливає на кімнату Q.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. Запит виконує MongoDB.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — 10:30–11:30 перетинає X → `409 ROOM_UNAVAILABLE`; власник у фільтрі не враховується, тож D1 і D2 однакові. У D2 одна активна бронь, ліміт не спрацьовує раніше.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. **Ризик поза умовами TC:** перевірка перетину не атомарна зі вставкою, тож паралельні запити можуть обійти її (див. TC-REQ-17.3.1.1).
- **Перевірити в runtime:** D1, D2 — `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-54` @ `80200fe` — підрахунок фільтрує за `OwnerId`, тому бронювання B не враховуються; у A — 0.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання. Підрахунок виконує MongoDB.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` — `Id` = `Guid.NewGuid()`; `OwnerId` із сесії; `TimeZone` = `Europe/Warsaw` з конфігу; `Status` = `Confirmed`; `Version` = 1; `CreatedAt` і `UpdatedAt` з одного `stamp`; `CancelledAt` = `null`; часові поля типу `DateTime`; одна вставка. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість N+1 (REQ-19.12); `_id` — UUID з відповіді; `OwnerId` = A (REQ-19.2.1); `TimeZone`, `Status`, `Version`, `CancelledAt` (REQ-19.5.1, REQ-19.6.1, REQ-19.7.1, REQ-19.9.1); `CreatedAt` = `UpdatedAt` (REQ-19.8.1); тип BSON Date у чотирьох полів (REQ-19.10.1).

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46-51,64-72,94` @ `80200fe` — `TITLE_REQUIRED` (D1) і `ROOM_UNAVAILABLE` (D2) повертаються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 — `422 TITLE_REQUIRED`, D2 — `409 ROOM_UNAVAILABLE`; кількість документів дорівнює N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-45` + `frontend/src/features/bookings/CreateBookingModal.tsx:94-98,207,229,239` @ `80200fe` — для всіх трьох наборів помилку формує клієнтська валідація: `errors.title` (D1), `errors.description` (D2), `errors.attendeeCount` (D3); `FieldError` стоїть під відповідним полем. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** D1 — помилка біля «Назва зустрічі», D2 — біля «Опис», D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35` + `backend/Neovercity.RoomBooking.Api/Program.cs:39-43` + `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — авторизація виконується в middleware до читання тіла запиту, тому `foo` не розбирається.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `401`, а не `400`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72` @ `80200fe` — тіло `409` складається зі сталих `code`, `message` і `fieldErrors.startTime`; даних X у ньому немає.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає `id`, `title`, `ownerId`, `startAt`, `endAt` бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — `ApiErrorResponse` має рівно `code`, `message`, `fieldErrors`; для порожнього `title` заповнюються всі три.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `422`; тіло містить `code` = `TITLE_REQUIRED`, `message`, `fieldErrors`.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47,85-89` + `frontend/src/features/bookings/CreateBookingModal.tsx:77-79,133-134` @ `80200fe` — клік викликає `setFormOpen(true)`, після чого рендериться модалка із заголовком «Нове бронювання». Напис на кнопці в коді — `＋ Нове бронювання` з повноширинним знаком `＋` (U+FF0B), а не `+` з кроку TC; врахувати при пошуку кнопки за текстом.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** клік по кнопці відкриває форму «Нове бронювання».

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:103-114` + `frontend/src/pages/BookingsPage.tsx:31-36,91-95` @ `80200fe` — після успіху `onCreated` закриває модалку й на 3,2 с показує «Бронювання створено ✓» (REQ-22.2.1).
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** після `201` форма закрита, підтвердження показано.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36,57-82` @ `80200fe` — нове бронювання додається на початок списку в стані сторінки без перезавантаження. Запиту списку з сервера в цій ревізії немає (коментар `BookingsPage.tsx:33`), тож з імплементацією `RB-16` цей код може змінитися.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться. Передумова TC — імплементований `RB-16`, якого в ревізії PR немає.
- **Перевірити в runtime:** після `201` бронювання видно у «Мої бронювання» без перезавантаження на середовищі з `RB-16`.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:43-75,115-129` @ `80200fe` — гілка помилки змінює тільки `fieldErrors` і `banner`; `fields` скидаються лише при відкритті форми.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** після `409 ROOM_UNAVAILABLE` усі сім полів містять введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101,127-129,142-149` @ `80200fe` — `pending` вмикається до запиту й вимикається у `finally`; кнопка має `disabled={pending || …}`. Під час запиту її напис змінюється на «Бронюю…» — врахувати при пошуку. Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** протягом затримки 5 с кнопка надсилання вимкнена.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Невідоме поле `foo` заборонене через `JsonUnmappedMemberHandling.Disallow`. Тому запит відхиляється на десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту з `foo` кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Об’єкт не десеріалізується в `string? Title`. Тому запит відхиляється на десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту з об’єктом у `title` кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — `4.5` не десеріалізується в `int? AttendeeCount`. Тому запит відхиляється на десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту з `attendeeCount` = `4.5` кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Поля `id` у контракті немає, тож спрацьовує `Disallow`. Тому запит відхиляється на десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту з клієнтським `id` кількість документів дорівнює N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21` + `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Об’єкт `{"$ne": null}` не десеріалізується в `string? Title` (D1), а ключ `$set` — невідоме поле (D2). Тому запит відхиляється на десеріалізації, обробник і `InsertAsync` не викликаються.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** після запиту D1 і D2 кількість документів дорівнює N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168,182-194` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — `title` і `description` обробляються як рядки: лише `Trim()` і довжина (D1–D3).
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`; значення після розбору JSON дорівнюють надісланим.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-94` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:14-16` @ `80200fe` — значення передаються драйверу як рядкові поля типізованого документа, а не як оператори (D1–D3). Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `Title` / `Description` документа дорівнюють надісланим рядкам.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155-168` + `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-83` @ `80200fe` — пробіли з країв обрізаються; 10:00–11:00 за Варшавою = 09:00Z–10:00Z. Фактичні імена в БД: `_id` замість `id`, решта полів у PascalCase (`OwnerId`, `RoomId`, `StartAt`, `Status` тощо), бо `BookingDocument` не задає інших імен.
- **Чому статичного аналізу недостатньо:** фактичний вміст колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** `Title` = `"Planning meeting"`, `StartAt` = `2030-11-05T09:00:00Z`, `EndAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141` + `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96` @ `80200fe` — запит прикладу проходить усі перевірки: вівторок, 60 хв, до початку 60 хв, 4 ≤ 8, 0 активних броней.
- **Чому статичного аналізу недостатньо:** код відповіді й тіло клієнт отримує через HTTP-конвеєр; фактичну відповідь підтверджує тільки виконання.
- **Перевірити в runtime:** `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — опція має шаблон `{room.name} · {room.capacity} місць`, що для «Рубін»/4 дає «Рубін · 4 місць». Маркер `⚠ неузгоджено` лишається.
- **Чому статичного аналізу недостатньо:** назва й місткість надходять з API під час виконання, показ опції — рендер.
- **Перевірити в runtime:** у полі «Кімната» є опція «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:137-151` @ `80200fe` — «Скасувати» задано сталим текстом, а напис кнопки надсилання залежить від стану: `pending ? 'Бронюю…' : 'Забронювати'`.
- **Чому статичного аналізу недостатньо:** поява й стан елементів — результат рендеру та подій у браузері, статично не доводяться.
- **Перевірити в runtime:** у відкритій формі до надсилання видно кнопки «Скасувати» та «Забронювати».

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35` + `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs` @ `80200fe` — задано summary, тіло `CreateBookingRequest`, відповідь `BookingResponse`, `ApiErrorResponse` для `400`, `401`, `404`, `409`, `422`; трансформер додає вимогу `CookieAuth`. Scalar підключається лише в `Development`.
- **Чому статичного аналізу недостатньо:** показ у Scalar — результат рендеру згенерованої специфікації.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` видно всі перелічені елементи й спільну схему `{code, message, fieldErrors}`.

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
