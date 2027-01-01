# Create room booking — Code Review

Тікет: `RB-13`  
Тест-кейси: `RB-13-test-cases-v6.md`  
PR Summary: `RB-13-pr-summary-v10.md`  
Код: `neoversity-ak/room-booking / PR #7 / commit 80200fee9b38c9e3da760a4c06d5c2e1f5a2eca9`  
Згенеровано: `2026-12-30`

## Результати:

| ID | Назва / пункт | Статус | Поверхня | Доказ у коді |
| --- | --- | --- | --- | --- |
| TC-REQ-4.1.1.1 | Підказка форми відображає змінений конфіг | FAIL + RUNTIME | [UI] | `CreateBookingModal.tsx:277-280` @ `80200fe` |
| TC-REQ-4.2.1 | Сервер застосовує змінені значення конфігу | FAIL + RUNTIME | [API] | `CreateBookingService.cs:11`, `CreateBookingService.cs:19`, `BookingFeatureExtensions.cs:12`, `BookingCreateValidation.cs:214-216`, `BookingCreateValidation.cs:237-242`, `BookingCreateValidation.cs:265-268` @ `80200fe` |
| TC-REQ-5.3.1.1 | Відсутній або не-UUID `roomId` відхиляється | RUNTIME | [API] | `BookingCreateValidation.cs:18-21`, `BookingCreateValidation.cs:43-46`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.3.1.2 | Відсутній або не-UUID `roomId`: документ не створюється | RUNTIME | [DB] | `BookingCreateValidation.cs:18-21`, `CreateBookingService.cs:20-25`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.5.1.1 | Запит без `description` приймається | RUNTIME | [API] | `CreateBookingRequest.cs:12`, `BookingCreateValidation.cs:177-180`, `CreateBookingService.cs:94-95` @ `80200fe` |
| TC-REQ-5.6.1.1 | Запит без `attendeeCount` відхиляється | RUNTIME | [API] | `BookingCreateValidation.cs:23-26`, `BookingCreateValidation.cs:43-46`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.6.1.2 | Запит без `attendeeCount`: документ не створюється | RUNTIME | [DB] | `BookingCreateValidation.cs:23-26`, `CreateBookingService.cs:20-25`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.7.1.1 | Запит без `date` відхиляється | RUNTIME | [API] | `BookingCreateValidation.cs:28-31`, `BookingCreateValidation.cs:43-46`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.7.1.2 | Запит без `date`: документ не створюється | RUNTIME | [DB] | `BookingCreateValidation.cs:28-31`, `CreateBookingService.cs:20-25`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.8.1.1 | Запит без `startTime` відхиляється | RUNTIME | [API] | `BookingCreateValidation.cs:33-36`, `BookingCreateValidation.cs:43-46`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.8.1.2 | Запит без `startTime`: документ не створюється | RUNTIME | [DB] | `BookingCreateValidation.cs:33-36`, `CreateBookingService.cs:20-25`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-5.9.1.1 | Запит без `endTime` відхиляється | RUNTIME | [API] | `BookingCreateValidation.cs:38-41`, `BookingCreateValidation.cs:43-46`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-5.9.1.2 | Запит без `endTime`: документ не створюється | RUNTIME | [DB] | `BookingCreateValidation.cs:38-41`, `CreateBookingService.cs:20-25`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-6.1.1.1 | Заголовок `Location` і модель у відповіді `201` · Додатково покриває: REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] | RUNTIME | [API] | `BookingFeatureExtensions.cs:73`, `BookingResponse.cs:3-38`, `CreateBookingService.cs:74-95` @ `80200fe` |
| TC-REQ-6.3.1.1 | `startAt`/`endAt` у відповіді — UTC ISO-8601 | RUNTIME | [API] | `OfficeTime.cs:40-48`, `BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-6.5.1.1 | Відповідь `201` не містить даних чужого бронювання | RUNTIME | [API] | `CreateBookingService.cs:64`, `CreateBookingService.cs:75-95`, `BookingStore.cs:53-61` @ `80200fe` |
| TC-REQ-7.1.1.1 | Запит без автентифікації | RUNTIME | [API] | `BookingFeatureExtensions.cs:35`, `AuthFeatureExtensions.cs:34-39`, `Program.cs:39-40` @ `80200fe` |
| TC-REQ-7.2.1.1 | Перенаправлення на sign-in | RUNTIME | [UI] | `App.tsx:17-24`, `RequireAuth.tsx:13-21` @ `80200fe` |
| TC-REQ-7.4.1 | Власник береться із сесії | RUNTIME | [API] | `BookingFeatureExtensions.cs:54`, `BookingFeatureExtensions.cs:63-66`, `CreateBookingService.cs:77`, `LoginService.cs:43-45` @ `80200fe` |
| TC-REQ-8.2.1.1 | `ownerId` у тілі запиту не спричиняє відхилення | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5-21`, `Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.1 | Чужий `ownerId` не змінює власника у відповіді | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5-21`, `Program.cs:14-17` @ `80200fe` |
| TC-REQ-8.2.2.2 | Чужий `ownerId` не змінює власника в документі | FAIL + RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `Program.cs:14-17` @ `80200fe` |
| TC-REQ-9.1.1.1 | Список кімнат містить лише активні `⚠ неузгоджено` | RUNTIME | [UI] | `RoomStore.cs:24-25`, `RoomFeatureExtensions.cs:33-39`, `CreateBookingModal.tsx:55-65`, `CreateBookingModal.tsx:187-191` @ `80200fe` |
| TC-REQ-9.2.1.1 | Кімнату деактивовано після вибору у формі | RUNTIME | [API] | `CreateBookingService.cs:27`, `CreateBookingService.cs:35-43`, `CreateBookingModal.tsx:105-113` @ `80200fe` |
| TC-REQ-9.3.1.1 | Кімнати немає в довіднику | RUNTIME | [API] | `CreateBookingService.cs:27-33`, `RoomStore.cs:21-22` @ `80200fe` |
| TC-REQ-9.4.1.1 | Неактивна кімната | RUNTIME | [API] | `CreateBookingService.cs:35-43` @ `80200fe` |
| TC-REQ-10.1.1.1 | Внутрішні пробіли `title` збережено у відповіді | RUNTIME | [API] | `BookingCreateValidation.cs:155`, `BookingCreateValidation.cs:168`, `BookingCreateValidation.cs:138`, `CreateBookingService.cs:79` @ `80200fe` |
| TC-REQ-10.1.1.2 | Внутрішні пробіли `title` збережено в документі | RUNTIME | [DB] | `BookingCreateValidation.cs:155`, `BookingCreateValidation.cs:138`, `CreateBookingService.cs:79`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-10.2.1.1 | Максимальна довжина `title` `⚠ неузгоджено` | RUNTIME | [API] | `BookingCreateValidation.cs:162-166`, `appsettings.json:26` @ `80200fe` |
| TC-REQ-10.3.1.1 | Порожній, пробільний, відсутній або `null` `title` | RUNTIME | [API] | `BookingCreateValidation.cs:149-160`, `BookingCreateValidation.cs:18-41`, `CreateBookingService.cs:47-51` @ `80200fe` |
| TC-REQ-10.4.1 | Форма без назви зустрічі не створює бронювання | RUNTIME | [DB] | `createValidation.ts:23-30`, `CreateBookingModal.tsx:94-98` @ `80200fe` |
| TC-REQ-11.1.1.1 | Максимальна довжина `description` | RUNTIME | [API] | `BookingCreateValidation.cs:182-192`, `appsettings.json:27` @ `80200fe` |
| TC-REQ-11.2.1.1 | Порожній `description` зберігається як `null` | RUNTIME | [DB] | `BookingCreateValidation.cs:177-186`, `BookingCreateValidation.cs:139`, `CreateBookingService.cs:80`, `BookingDocument.cs:16` @ `80200fe` |
| TC-REQ-11.3.1.1 | HTML і Markdown в описі у відповіді без змін | RUNTIME | [API] | `BookingCreateValidation.cs:182-194`, `BookingResponse.cs:26` @ `80200fe` |
| TC-REQ-11.3.1.2 | HTML і Markdown в описі у документі без змін | RUNTIME | [DB] | `BookingCreateValidation.cs:182-194`, `CreateBookingService.cs:80`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-12.1.1.1 | `attendeeCount` нижче мінімуму | RUNTIME | [API] | `BookingCreateValidation.cs:117-120` @ `80200fe` |
| TC-REQ-12.2.1.1 | `attendeeCount` понад місткість | RUNTIME | [API] | `BookingCreateValidation.cs:121-124`, `CreateBookingService.cs:46` @ `80200fe` |
| TC-REQ-12.3.1.1 | Місткість зменшено після заповнення форми | RUNTIME | [API] | `CreateBookingService.cs:27`, `CreateBookingService.cs:46`, `BookingCreateValidation.cs:121-124`, `createValidation.ts:43-45` @ `80200fe` |
| TC-REQ-12.4.1 | `attendeeCount` на межах дозволеного діапазону | RUNTIME | [API] | `BookingCreateValidation.cs:117-124` @ `80200fe` |
| TC-REQ-13.1.1.1 | Кінець раніше за початок не переноситься на наступну дату | RUNTIME | [API] | `BookingCreateValidation.cs:204-219` @ `80200fe` |
| TC-REQ-13.2.1.1 | Літній час: UTC у відповіді | RUNTIME | [API] | `OfficeTime.cs:40-48`, `BookingResponse.cs:28-29` @ `80200fe` |
| TC-REQ-13.2.1.2 | Літній час: UTC у документі | RUNTIME | [DB] | `OfficeTime.cs:40-48`, `CreateBookingService.cs:82-83`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-13.4.1.1 | Неправильний формат або неіснуючі дата/час | RUNTIME | [API] | `OfficeTime.cs:18-38`, `BookingCreateValidation.cs:58-84`, `CreateBookingService.cs:20-25` @ `80200fe` |
| TC-REQ-13.5.1 | Часовий пояс пристрою не впливає на збережений час | RUNTIME | [DB] | `CreateBookingModal.tsx:110-112`, `OfficeTime.cs:40-48`, `CreateBookingService.cs:82-83` @ `80200fe` |
| TC-REQ-14.1.1.1 | Час не вирівняний на крок 15 хвилин | RUNTIME | [API] | `BookingCreateValidation.cs:208-212`, `appsettings.json:24` @ `80200fe` |
| TC-REQ-14.2.1.1 | Кінець дорівнює початку | RUNTIME | [API] | `BookingCreateValidation.cs:214-218` @ `80200fe` |
| TC-REQ-14.3.1 | Межі тривалості зустрічі | RUNTIME | [API] | `BookingCreateValidation.cs:214-218`, `appsettings.json:22-23` @ `80200fe` |
| TC-REQ-15.1.1.1 | Початок у час відкриття | RUNTIME | [API] | `BookingCreateValidation.cs:237-245`, `appsettings.json:18` @ `80200fe` |
| TC-REQ-15.2.1.1 | Кінець у час закриття | RUNTIME | [API] | `BookingCreateValidation.cs:237-245`, `appsettings.json:19` @ `80200fe` |
| TC-REQ-15.3.1.1 | Початок у час закриття | RUNTIME | [API] | `BookingCreateValidation.cs:242-245` @ `80200fe` |
| TC-REQ-15.4.1 | Дні тижня й робочі години | RUNTIME | [API] | `BookingCreateValidation.cs:230-245` @ `80200fe` |
| TC-REQ-16.1.1.1 | Мінімальний час до початку — 30 хвилин | RUNTIME | [API] | `BookingCreateValidation.cs:258-263`, `CreateBookingService.cs:45` @ `80200fe` |
| TC-REQ-16.2.1.1 | Горизонт бронювання — 30 днів | RUNTIME | [API] | `BookingCreateValidation.cs:265-269`, `OfficeTime.cs:58-62` @ `80200fe` |
| TC-REQ-16.3.1.1 | Вікно бронювання рахується за серверним часом | RUNTIME | [API] | `CreateBookingService.cs:45`, `BookingCreateValidation.cs:258-263`, `createValidation.ts:47-55` @ `80200fe` |
| TC-REQ-16.3.1.2 | Годинник пристрою не дає створити бронювання поза вікном | RUNTIME | [DB] | `CreateBookingService.cs:45-51`, `BookingCreateValidation.cs:258-263`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-17.1.1.1 | Суміжні інтервали тієї ж кімнати | RUNTIME | [API] | `BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.2.1.1 | Той самий інтервал в іншій кімнаті | RUNTIME | [API] | `BookingStore.cs:53-57` @ `80200fe` |
| TC-REQ-17.3.1.1 | Одночасні запити на один слот: відповіді | FAIL + RUNTIME | [API] | `CreateBookingService.cs:64`, `CreateBookingService.cs:94`, `BookingStore.cs:15-30`, `BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.3.2.1 | Одночасні запити на один слот: документи | FAIL + RUNTIME | [DB] | `CreateBookingService.cs:64`, `CreateBookingService.cs:94`, `BookingStore.cs:15-30`, `BookingStore.cs:46-62` @ `80200fe` |
| TC-REQ-17.4.1 | Перетин із `Confirmed`-бронюванням тієї ж кімнати | RUNTIME | [API] | `CreateBookingService.cs:53-72`, `BookingStore.cs:53-61` @ `80200fe` |
| TC-REQ-18.1.1.1 | Одночасні запити на межі ліміту: відповіді | FAIL + RUNTIME | [API] | `appsettings.json:25`, `BookingOptions.cs:23`, `CreateBookingService.cs:53-62`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-18.1.2.1 | Одночасні запити на межі ліміту: документи | FAIL + RUNTIME | [DB] | `appsettings.json:25`, `BookingOptions.cs:23`, `CreateBookingService.cs:53-62`, `BookingStore.cs:36-44` @ `80200fe` |
| TC-REQ-18.2.1 | Ліміт активних бронювань | FAIL + RUNTIME | [API] | `appsettings.json:25`, `BookingOptions.cs:23`, `CreateBookingService.cs:53-62` @ `80200fe` |
| TC-REQ-18.4.1 | Бронювання враховується в ліміті до завершення | FAIL + RUNTIME | [API] | `appsettings.json:25`, `BookingOptions.cs:23`, `CreateBookingService.cs:53-62`, `BookingStore.cs:40-44` @ `80200fe` |
| TC-REQ-18.6.1 | Бронювання іншого користувача не входять у ліміт | RUNTIME | [API] | `BookingStore.cs:40-44`, `CreateBookingService.cs:53-54` @ `80200fe` |
| TC-REQ-19.1.1.1 | Документ створеного бронювання · Додатково покриває: REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] | RUNTIME | [DB] | `BookingDocument.cs:7-38`, `CreateBookingService.cs:74-95`, `BookingStore.cs:33-34` @ `80200fe` |
| TC-REQ-19.11.1.1 | Відхилений запит не записує документа | RUNTIME | [DB] | `CreateBookingService.cs:47-51`, `CreateBookingService.cs:64-72`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-20.1.1.1 | Помилку показано біля відповідного поля `⚠ неузгоджено` | RUNTIME | [UI] | `createValidation.ts:29-45`, `CreateBookingModal.tsx:94-98`, `CreateBookingModal.tsx:207`, `CreateBookingModal.tsx:229`, `CreateBookingModal.tsx:239`, `CreateBookingModal.tsx:338-348` @ `80200fe` |
| TC-REQ-20.2.1.1 | Автентифікація перевіряється раніше за структуру запиту | RUNTIME | [API] | `BookingFeatureExtensions.cs:35`, `Program.cs:39-43`, `AuthFeatureExtensions.cs:34-39` @ `80200fe` |
| TC-REQ-20.2.2.1 | Повертається перша помилка за порядком перевірок | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20`, `CreateBookingService.cs:20-72`, `BookingCreateValidation.cs:110-128` @ `80200fe` |
| TC-REQ-20.3.1.1 | Відповідь `409` не розкриває чужого бронювання | RUNTIME | [API] | `CreateBookingService.cs:64-72`, `BookingStore.cs:47-62` @ `80200fe` |
| TC-REQ-20.4.1 | Формат тіла помилки | RUNTIME | [API] | `ApiErrorResponse.cs:3-6`, `BookingCreateValidation.cs:130-136`, `BookingFeatureExtensions.cs:68-71` @ `80200fe` |
| TC-REQ-21.1.2.1 | Підказка місткості після вибору кімнати | FAIL + RUNTIME | [UI] | `CreateBookingModal.tsx:194-199` @ `80200fe` |
| TC-REQ-21.7.1 | Відкриття форми зі сторінки «Мої бронювання» | RUNTIME | [UI] | `BookingsPage.tsx:45-47`, `BookingsPage.tsx:85-89`, `CreateBookingModal.tsx:77-79`, `CreateBookingModal.tsx:134` @ `80200fe` |
| TC-REQ-22.1.1.1 | Форма закривається з підтвердженням після `201` · Додатково покриває: REQ-22.2.1 [UI] | RUNTIME | [UI] | `CreateBookingModal.tsx:114`, `BookingsPage.tsx:31-36`, `BookingsPage.tsx:91-95` @ `80200fe` |
| TC-REQ-22.3.1.1 | Нове бронювання з'являється у «Мої бронювання» | RUNTIME | [UI] | `BookingsPage.tsx:31-36`, `BookingsPage.tsx:57-82` @ `80200fe` |
| TC-REQ-22.4.1.1 | Введені значення зберігаються після `409` | RUNTIME | [UI] | `CreateBookingModal.tsx:115-129`, `CreateBookingModal.tsx:43-75` @ `80200fe` |
| TC-REQ-22.5.1 | Кнопка вимкнена під час запиту `⚠ неузгоджено` | RUNTIME | [UI] | `CreateBookingModal.tsx:101`, `CreateBookingModal.tsx:127-129`, `CreateBookingModal.tsx:142-149` @ `80200fe` |
| TC-REQ-23.1.1.1 | Невідоме поле відхиляється | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe` |
| TC-REQ-23.1.1.2 | Невідоме поле: документ не створюється | RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.2.1.1 | Об'єкт у скалярному полі відхиляється | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe` |
| TC-REQ-23.2.1.2 | Об'єкт у скалярному полі: документ не створюється | RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.3.1.1 | Дробовий `attendeeCount` відхиляється | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe` |
| TC-REQ-23.3.1.2 | Дробовий `attendeeCount`: документ не створюється | RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.4.1.1 | Клієнтський `id` відхиляється | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe` |
| TC-REQ-23.4.1.2 | Клієнтський `id`: документ не створюється | RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.5.1.1 | Оператори MongoDB відхиляються | FAIL + RUNTIME | [API] | `CreateBookingRequest.cs:5`, `Program.cs:14-19`, `JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe` |
| TC-REQ-23.5.1.2 | Оператори MongoDB: документ не створюється | RUNTIME | [DB] | `CreateBookingRequest.cs:5-21`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-23.6.1 | Невідповідний JSON-тип відхиляється | FAIL + RUNTIME | [API] | `Program.cs:14-17`, `CreateBookingRequest.cs:14` @ `80200fe` |
| TC-REQ-23.6.2 | Невідповідний JSON-тип: документ не створюється | FAIL + RUNTIME | [DB] | `Program.cs:14-17`, `CreateBookingRequest.cs:14`, `CreateBookingService.cs:94` @ `80200fe` |
| TC-REQ-24.1.1 | Вільний текст із HTML або операторами у відповіді без змін | RUNTIME | [API] | `BookingCreateValidation.cs:155`, `BookingCreateValidation.cs:182-194`, `BookingResponse.cs:25-26` @ `80200fe` |
| TC-REQ-24.1.2 | Вільний текст із HTML або операторами у документі без змін | RUNTIME | [DB] | `BookingCreateValidation.cs:155`, `BookingCreateValidation.cs:182-194`, `CreateBookingService.cs:79-80`, `BookingStore.cs:33-34` @ `80200fe` |
| TC-REQ-25.1.1 | Запис про відхилену спробу створення `⚠ неузгоджено` | FAIL + RUNTIME | [Logs] | `CreateBookingService.cs:99-108`, `CreateBookingService.cs:47-51` @ `80200fe` |
| TC-REQ-27.1.1.1 | Приклад із тікета: збережені значення | RUNTIME | [DB] | `BookingCreateValidation.cs:155`, `OfficeTime.cs:40-48`, `CreateBookingService.cs:79-94` @ `80200fe` |
| TC-REQ-27.3.1 | Приклад із тікета: успішне створення | RUNTIME | [API] | `CreateBookingService.cs:14-96`, `BookingCreateValidation.cs:101-141` @ `80200fe` |
| REQ-21.1.1 | В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено` | RUNTIME | [UI] | `CreateBookingModal.tsx:187-191`, `RoomFeatureExtensions.cs:33-39` @ `80200fe` |
| REQ-21.2.1 | Форма «Нове бронювання» містить поле «Назва зустрічі *» з placeholder «Напр. Планування спринту». | PASS | [UI] | `CreateBookingModal.tsx:203-212` @ `80200fe` |
| REQ-21.3.1 | Форма «Нове бронювання» містить поле «Опис» з placeholder «Необов’язково». | PASS | [UI] | `CreateBookingModal.tsx:214-230` @ `80200fe` |
| REQ-21.4.1 | Форма «Нове бронювання» містить усі поля: «Учасників *», «Дата *», «Початок *», «Кінець *». | PASS | [UI] | `CreateBookingModal.tsx:233-274` @ `80200fe` |
| REQ-21.5.1 | За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней». | FAIL + RUNTIME | [UI] | `CreateBookingModal.tsx:277-280`, `appsettings.json:25` @ `80200fe` |
| REQ-21.6.1 | Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати». | RUNTIME | [UI] | `CreateBookingModal.tsx:139-149` @ `80200fe` |
| REQ-26.1.1 | У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`. | RUNTIME | [UI] | `BookingFeatureExtensions.cs:21-35`, `ApiErrorResponse.cs:3-6`, `OpenApiExtensions.cs:41-56`, `OpenApiExtensions.cs:63-69` @ `80200fe` |
| REQ-26.2 | OpenAPI-специфікація містить операцію `POST /api/bookings`. | RUNTIME | [API] | `BookingFeatureExtensions.cs:21-35`, `OpenApiExtensions.cs:15`, `OpenApiExtensions.cs:63-68` @ `80200fe` |
| REQ-26.3 | Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації. | RUNTIME | [API] | `api.ts:39-41`, `RoomFeatureExtensions.cs:17-24`, `OpenApiExtensions.cs:63-68` @ `80200fe` |

## Знахідки:

### FAIL + RUNTIME: TC-REQ-4.1.1.1 [UI] — Підказка форми відображає змінений конфіг

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280` @ `80200fe`.
- **Очікувано:** після зміни конфігу підказка = «Офісний час (Europe/Warsaw) · Пн–Пт 10:00–17:00 · 30–120 хв · крок 15 хв · до 3 активних броней».
- **Фактично:** текст підказки жорстко заданий у розмітці: «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 3 активних броней». Конфіг розкладу фронтенд не отримує, тому години й тривалість не зміняться.
- **Перевірити в runtime:** підказка після зміни конфігу.

### FAIL + RUNTIME: TC-REQ-4.2.1 [API] — Сервер застосовує змінені значення конфігу

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:11`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:19`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:12`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-216`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-242`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-268` @ `80200fe`.
- **Очікувано:** після зміни параметра в конфігу запит обробляється за новим значенням (D1–D4).
- **Фактично:** усі чотири параметри читаються з `BookingOptions`, а не захардкоджені, і з новими значеннями гілки дають очікувані коди D1–D4. Проте сервіс використовує `IOptions` для `BookingOptions`: значення кешується на весь час роботи процесу, тож зміна конфігу без перезапуску не застосується. TC не містить кроку перезапуску, тому розбіжність можлива (правило 11 `status-routing.md`).
- **Перевірити в runtime:** D1–D4 без перезапуску бекенда та після нього; якщо після перезапуску всі набори проходять, причина лише в кешуванні `IOptions`.

### FAIL + RUNTIME: TC-REQ-8.2.1.1 [API] — `ownerId` у тілі запиту не спричиняє відхилення

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** D1–D5 — `201`, `ownerId` у тілі ігнорується незалежно від типу.
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля. Десеріалізація падає, запит відхиляється з `400` до виклику сервісу; винятку для `ownerId` немає. Проблемні всі набори D1–D5.
- **Перевірити в runtime:** D1–D5 — код відповіді.

### FAIL + RUNTIME: TC-REQ-8.2.2.1 [API] — Чужий `ownerId` не змінює власника у відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** `ownerId` у відповіді дорівнює користувачу сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля. Десеріалізація падає, запит відхиляється з `400` до виклику сервісу; винятку для `ownerId` немає. Бронювання немає, тож `ownerId` у відповіді відсутній.
- **Перевірити в runtime:** код і тіло відповіді на запит із чужим `ownerId`.

### FAIL + RUNTIME: TC-REQ-8.2.2.2 [DB] — Чужий `ownerId` не змінює власника в документі

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-17` @ `80200fe`.
- **Очікувано:** `201`; `ownerId` документа дорівнює користувачу сесії (A).
- **Фактично:** `CreateBookingRequest` не має поля `ownerId`, а `JsonUnmappedMemberHandling.Disallow` забороняє невідомі поля. Десеріалізація падає, запит відхиляється з `400` до виклику сервісу; винятку для `ownerId` немає. Документ не створюється.
- **Перевірити в runtime:** код відповіді та наявність документа.
- **Фактичні імена полів у БД:** `_id`, `OwnerId`.

### FAIL + RUNTIME: TC-REQ-17.3.1.1 [API] — Одночасні запити на один слот: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** рівно один запит отримує `201`, інший — `409 ROOM_UNAVAILABLE`.
- **Фактично:** перевірка `HasOverlapAsync` і вставка `InsertAsync` — окремі операції без транзакції чи блокування (це зазначено в коментарі `BookingStore.cs:46`); унікального індексу, що заборонив би перетин, немає. Два паралельні запити можуть обидва не побачити перетину й отримати `201`.
- **Перевірити в runtime:** кілька серій паралельних запитів: гонка проявляється не щоразу.

### FAIL + RUNTIME: TC-REQ-17.3.2.1 [DB] — Одночасні запити на один слот: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:15-30`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:46-62` @ `80200fe`.
- **Очікувано:** у `bookings` рівно один `Confirmed`-документ на інтервал.
- **Фактично:** перевірка `HasOverlapAsync` і вставка `InsertAsync` — окремі операції без транзакції чи блокування (це зазначено в коментарі `BookingStore.cs:46`); унікального індексу, що заборонив би перетин, немає. Два паралельні запити можуть обидва не побачити перетину та створити два документи.
- **Перевірити в runtime:** кількість документів після кількох серій паралельних запитів.
- **Фактичні імена полів у БД:** `RoomId`, `Status`, `StartAt`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.1.1.1 [API] — Одночасні запити на межі ліміту: відповіді

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** рівно один запит отримує `201`, інший — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5. За 4 наявних бронювань обидва запити отримають `422`. Крім того, підрахунок і вставка не атомарні: навіть за ліміту 5 обидва паралельні запити могли б пройти.
- **Перевірити в runtime:** відповіді на паралельні запити; після виправлення ліміту — кілька серій для виявлення гонки.

### FAIL + RUNTIME: TC-REQ-18.1.2.1 [DB] — Одночасні запити на межі ліміту: документи

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:36-44` @ `80200fe`.
- **Очікувано:** після двох запитів рівно 5 активних confirmed-бронювань.
- **Фактично:** чинний ліміт — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5. Обидва запити відхиляються, тож залишиться 4 документи. За ліміту 5 неатомарний підрахунок міг би дати 6.
- **Перевірити в runtime:** кількість активних документів користувача A.
- **Фактичні імена полів у БД:** `OwnerId`, `Status`, `EndAt`.

### FAIL + RUNTIME: TC-REQ-18.2.1 [API] — Ліміт активних бронювань

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62` @ `80200fe`.
- **Очікувано:** D1 (4 активні) — `201`; D2 (5 активних) — `422 ACTIVE_BOOKING_LIMIT`.
- **Фактично:** чинний ліміт — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5. Проблемний набір D1: 4 ≥ 3 → `422`. D2 відповідає очікуванню.
- **Перевірити в runtime:** D1 і D2 — код відповіді.

### FAIL + RUNTIME: TC-REQ-18.4.1 [API] — Бронювання враховується в ліміті до завершення

- **Код:** `backend/Neovercity.RoomBooking.Api/appsettings.json:25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingOptions.cs:23`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-62`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44` @ `80200fe`.
- **Очікувано:** D1 (бронювання триває) — `422`; D2 (одне завершилося, активних 4) — `201`.
- **Фактично:** чинний ліміт — 3 (`appsettings.json:25`, `BookingOptions.cs:23`), а не 5. Проблемний набір D2: 4 ≥ 3 → `422`. Умова `EndAt > nowUtc` коректно виключає завершене бронювання, D1 відповідає очікуванню.
- **Перевірити в runtime:** D1 і D2 — код відповіді.

### FAIL + RUNTIME: TC-REQ-20.2.2.1 [API] — Повертається перша помилка за порядком перевірок

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-72`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:110-128` @ `80200fe`.
- **Очікувано:** D1–D10 — перша помилка за порядком; D1 — `400 INVALID_REQUEST`.
- **Фактично:** проблемний набір D1 (невідоме поле `foo`). Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується. D2–D10 відповідають очікуванням: порядок у сервісі — кімната → активність → поля й час → ліміт → перетин, а `code` береться від першої помилки.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`; D2–D10 — `code` кожного набору.

### FAIL + RUNTIME: TC-REQ-21.1.2.1 [UI] — Підказка місткості після вибору кімнати

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:194-199` @ `80200fe`.
- **Очікувано:** під полем показано підказку «Місткість: 4 осіб».
- **Фактично:** рендериться мітка кімнати й текст «· місткість: 4 осіб»: з малої літери та з початковим розділювачем «·». Число місткості правильне, текст не збігається з очікуваним дослівно.
- **Перевірити в runtime:** текст підказки після вибору «Рубін».

### FAIL + RUNTIME: TC-REQ-23.1.1.1 [API] — Невідоме поле відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe`.
- **Очікувано:** код відповіді `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** поле `foo` відхиляється як невідоме. Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`.

### FAIL + RUNTIME: TC-REQ-23.2.1.1 [API] — Об'єкт у скалярному полі відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe`.
- **Очікувано:** код відповіді `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** об'єкт не десеріалізується в `string`. Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`.

### FAIL + RUNTIME: TC-REQ-23.3.1.1 [API] — Дробовий `attendeeCount` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe`.
- **Очікувано:** код відповіді `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** `4.5` не десеріалізується в `int`. Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`.

### FAIL + RUNTIME: TC-REQ-23.4.1.1 [API] — Клієнтський `id` відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe`.
- **Очікувано:** код відповіді `400`, `code` = `INVALID_REQUEST`.
- **Фактично:** поле `id` відсутнє в моделі запиту й відхиляється як невідоме. Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`.

### FAIL + RUNTIME: TC-REQ-23.5.1.1 [API] — Оператори MongoDB відхиляються

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5`, `backend/Neovercity.RoomBooking.Api/Program.cs:14-19`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/JsonRequestExceptionHandler.cs:18-21`, `docker-compose.yml:20` @ `80200fe`.
- **Очікувано:** D1, D2 — `400 INVALID_REQUEST`.
- **Фактично:** D1 — об'єкт не десеріалізується в `string`; D2 — ключ `$set` невідомий. Обидва набори відхиляються. Обробник `JsonRequestExceptionHandler` повертає `code` = `INVALID_REQUEST` лише якщо фреймворк кидає `BadHttpRequestException`. `RouteHandlerOptions.ThrowOnBadRequest` у `Program.cs` не задано, а за замовчуванням його ввімкнено тільки в середовищі `Development`. В інших середовищах помилка десеріалізації дає `400` з порожнім тілом, тобто без `code`. TC не задає `ASPNETCORE_ENVIRONMENT`, тому розбіжність можлива (правило 11 `status-routing.md`). У `docker-compose.yml:20` вказано `Development` — там очікування виконується.
- **Перевірити в runtime:** з'ясувати `ASPNETCORE_ENVIRONMENT` тестового середовища та перевірити, що відповідь `400` має тіло з `code` = `INVALID_REQUEST`.

### FAIL + RUNTIME: TC-REQ-23.6.1 [API] — Невідповідний JSON-тип відхиляється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14` @ `80200fe`.
- **Очікувано:** D1–D3 — код відповіді не `2xx`.
- **Фактично:** проблемний набір D2 (`attendeeCount` = `"4"`): `CreateBookingRequest.AttendeeCount` має тип `int?`, а HTTP JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків. `Program.cs:14-17` змінює лише `UnmappedMemberHandling`, `NumberHandling` не обмежено. Значення читається як 4, і запит отримує `201`. D1 і D3 відхиляються.
- **Перевірити в runtime:** D1–D3 — код відповіді.

### FAIL + RUNTIME: TC-REQ-23.6.2 [DB] — Невідповідний JSON-тип: документ не створюється

- **Код:** `backend/Neovercity.RoomBooking.Api/Program.cs:14-17`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:14`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe`.
- **Очікувано:** D1–D3 — кількість документів = N.
- **Фактично:** проблемний набір D2 (`attendeeCount` = `"4"`): `CreateBookingRequest.AttendeeCount` має тип `int?`, а HTTP JSON-опції ASP.NET Core за замовчуванням (`JsonSerializerDefaults.Web`) дозволяють читати числа з рядків. `Program.cs:14-17` змінює лише `UnmappedMemberHandling`, `NumberHandling` не обмежено. Запит проходить валідацію, і документ створюється: N+1. Для D1 і D3 запису немає.
- **Перевірити в runtime:** D1–D3 — кількість документів.

### FAIL + RUNTIME: TC-REQ-25.1.1 [Logs] — Запис про відхилену спробу створення `⚠ неузгоджено`

- **Код:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:99-108`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:47-51` @ `80200fe`.
- **Очікувано:** є запис про відхилену спробу з причиною `TITLE_REQUIRED`.
- **Фактично:** для помилки з `FieldErrors` пишеться лише `booking create failed owner={OwnerId} fields={Fields}` — власник і кількість полів. `error.Code` не логується, тому причину за записом визначити не можна.
- **Перевірити в runtime:** вміст лог-запису після `422 TITLE_REQUIRED`.

### FAIL + RUNTIME: REQ-21.5.1 [UI] — За чинних значень конфігу під полями форми «Нове бронювання» показано підказку «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».

- **Код:** `frontend/src/features/bookings/CreateBookingModal.tsx:277-280`, `backend/Neovercity.RoomBooking.Api/appsettings.json:25` @ `80200fe`.
- **Очікувано:** «Офісний час (Europe/Warsaw) · Пн–Пт 09:00–18:00 · 30–240 хв · крок 15 хв · до 5 активних броней».
- **Фактично:** текст жорстко заданий і закінчується на «до 3 активних броней»; решта тексту збігається.
- **Перевірити в runtime:** текст підказки під полями форми.

### RUNTIME: TC-REQ-5.3.1.1 [API] — Відсутній або не-UUID `roomId` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — D1 (`null`) і D2 (`Guid.TryParse` = false): `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400` до пошуку кімнати й вставки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1 і D2 — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.3.1.2 [DB] — Відсутній або не-UUID `roomId`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — для D1 і D2 сервіс завершується до єдиного виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 і D2 — кількість документів = N.

### RUNTIME: TC-REQ-5.5.1.1 [API] — Запит без `description` приймається

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:12`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-180`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94-95` @ `80200fe` — `Description` — nullable без обов'язковості; `null` не дає помилки, потік доходить до `201`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без `description` повертає `201`.

### RUNTIME: TC-REQ-5.6.1.1 [API] — Запит без `attendeeCount` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `attendeeCount` додає помилку поля: `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400` до пошуку кімнати й вставки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без `attendeeCount` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.6.1.2 [DB] — Запит без `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:23-26`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — без `attendeeCount` сервіс завершується до виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.7.1.1 [API] — Запит без `date` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `date` додає помилку поля: `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400` до пошуку кімнати й вставки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без `date` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.7.1.2 [DB] — Запит без `date`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:28-31`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — без `date` сервіс завершується до виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.8.1.1 [API] — Запит без `startTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `startTime` додає помилку поля: `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400` до пошуку кімнати й вставки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без `startTime` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.8.1.2 [DB] — Запит без `startTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:33-36`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — без `startTime` сервіс завершується до виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-5.9.1.1 [API] — Запит без `endTime` відхиляється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:43-46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — відсутній `endTime` додає помилку поля: `ValidateStructure` повертає `INVALID_REQUEST`, сервіс — статус `400` до пошуку кімнати й вставки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без `endTime` — код відповіді не `2xx`.

### RUNTIME: TC-REQ-5.9.1.2 [DB] — Запит без `endTime`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:38-41`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — без `endTime` сервіс завершується до виклику `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-6.1.1.1 [API] — Заголовок `Location` і модель у відповіді `201`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:73`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:3-38`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95` @ `80200fe` — `Location` будується з `booking.Id` тієї самої відповіді; `BookingResponse` містить усі 16 полів, `_id` немає; три поля скасування = `null`; відповідь і документ створюються з одного `BookingDocument`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення. Збіг із документом потребує читання БД.
- **Перевірити в runtime:** кроки 1–5: `201`, `Location`, склад полів, `null` у полях скасування, збіг значень із документом (REQ-6.2.1, REQ-6.2.2, REQ-6.4.1, REQ-6.4.2, REQ-6.6).
- **Додатково покриває:** REQ-6.2.1 [API], REQ-6.2.2 [API], REQ-6.4.1 [API], REQ-6.4.2 [API], REQ-6.6 [API] — статус той самий.
- **Фактичні імена полів у БД:** `_id`, `OwnerId`, `RoomId`, `Title`, `Description`, `AttendeeCount`, `StartAt`, `EndAt`, `TimeZone`, `Status`, `Version`, `CreatedAt`, `UpdatedAt`.
- **Ризик поза умовами TC:** REQ-6.6 — відповідь будується з об'єкта в пам'яті (`CreateBookingService.cs:74`, `:95`), де `createdAt`/`updatedAt` мають точність 100 нс, а BSON Date зберігає мілісекунди. За реального годинника значення можуть відрізнятися частками мілісекунди; за зафіксованого `08:00:00.000Z` розбіжності немає. У runtime помітно за понад трьома знаками дробової частини секунд у відповіді.

### RUNTIME: TC-REQ-6.3.1.1 [API] — `startAt`/`endAt` у відповіді — UTC ISO-8601

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — час конвертується з `Europe/Warsaw` в UTC, `DateTimeKind.Utc` серіалізується із суфіксом `Z`; для листопада 10:00 → 09:00Z, 11:00 → 10:00Z.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `startAt` = `2030-11-05T09:00:00Z`, `endAt` = `2030-11-05T10:00:00Z`.

### RUNTIME: TC-REQ-6.5.1.1 [API] — Відповідь `201` не містить даних чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:75-95`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` @ `80200fe` — `HasOverlapAsync` повертає лише `bool`; відповідь будується тільки з нового документа.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`; у тілі немає `id`, `title`, `ownerId` бронювання X.

### RUNTIME: TC-REQ-7.1.1.1 [API] — Запит без автентифікації

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`, `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39`, `backend/Neovercity.RoomBooking.Api/Program.cs:39-40` @ `80200fe` — ендпоінт має `RequireAuthorization()`; cookie-подія `OnRedirectToLogin` замість редиректу ставить `401`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** запит без сесії повертає `401`.

### RUNTIME: TC-REQ-7.2.1.1 [UI] — Перенаправлення на sign-in

- **Перевірено по коду:** `frontend/src/app/App.tsx:17-24`, `frontend/src/features/auth/RequireAuth.tsx:13-21` @ `80200fe` — маршрут `/bookings` обгорнуто в `RequireAuth`; без користувача рендериться `Navigate` на `/sign-in?from=…`.
- **Чому статичного аналізу недостатньо:** фактичне перенаправлення залежить від відповіді сесії та роутера в браузері.
- **Перевірити в runtime:** неавтентифікований перехід на `/bookings` веде на sign-in.

### RUNTIME: TC-REQ-7.4.1 [API] — Власник береться із сесії

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:54`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:63-66`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:77`, `backend/Neovercity.RoomBooking.Api/Features/Auth/LoginService.cs:43-45` @ `80200fe` — `ownerId` береться з claim `NameIdentifier`, який логін заповнює `user.Id`; ролі не перевіряються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`; `ownerId` = ідентифікатор користувача A.

### RUNTIME: TC-REQ-9.1.1.1 [UI] — Список кімнат містить лише активні `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:24-25`, `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39`, `frontend/src/features/bookings/CreateBookingModal.tsx:55-65`, `frontend/src/features/bookings/CreateBookingModal.tsx:187-191` @ `80200fe` — `ListActiveAsync` фільтрує `IsActive`; форма рендерить лише отриманий список.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача.
- **Перевірити в runtime:** D1 — «Сапфір» є у списку; D2 — «Опал» відсутній.

### RUNTIME: TC-REQ-9.2.1.1 [API] — Кімнату деактивовано після вибору у формі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43`, `frontend/src/features/bookings/CreateBookingModal.tsx:105-113` @ `80200fe` — сервер читає кімнату з БД під час кожного створення; неактивна → `422 ROOM_INACTIVE`. Форма надсилає раніше вибраний `roomId`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** після деактивації кімнати `POST` повертає `422 ROOM_INACTIVE`.

### RUNTIME: TC-REQ-9.3.1.1 [API] — Кімнати немає в довіднику

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27-33`, `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomStore.cs:21-22` @ `80200fe` — `FindByIdAsync` повертає `null` → `404 ROOM_NOT_FOUND`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `404`, `code` = `ROOM_NOT_FOUND`.

### RUNTIME: TC-REQ-9.4.1.1 [API] — Неактивна кімната

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:35-43` @ `80200fe` — `IsActive` = false → `422 ROOM_INACTIVE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422`, `code` = `ROOM_INACTIVE`.

### RUNTIME: TC-REQ-10.1.1.1 [API] — Внутрішні пробіли `title` збережено у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:168`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:138`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79` @ `80200fe` — до `title` застосовується лише `Trim()`; внутрішні пробіли не змінюються.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`; `title` = `"Sprint   planning"`.

### RUNTIME: TC-REQ-10.1.1.2 [DB] — Внутрішні пробіли `title` збережено в документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:138`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується значення після `Trim()` без зміни внутрішніх пробілів.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** `title` документа = `"Sprint   planning"`.
- **Фактичні імена полів у БД:** `_id`, `Title`.

### RUNTIME: TC-REQ-10.2.1.1 [API] — Максимальна довжина `title` `⚠ неузгоджено`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:162-166`, `backend/Neovercity.RoomBooking.Api/appsettings.json:26` @ `80200fe` — межа `> 100`: D1 (100) проходить, D2 (101) → `TITLE_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 TITLE_TOO_LONG`.

### RUNTIME: TC-REQ-10.3.1.1 [API] — Порожній, пробільний, відсутній або `null` `title`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:149-160`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:18-41`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:47-51` @ `80200fe` — `title` не входить у структурну перевірку; `null`/відсутній (D3, D4) і порожній після `Trim()` (D1, D2) → `TITLE_REQUIRED`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1–D4 — `422 TITLE_REQUIRED`.

### RUNTIME: TC-REQ-10.4.1 [DB] — Форма без назви зустрічі не створює бронювання

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:23-30`, `frontend/src/features/bookings/CreateBookingModal.tsx:94-98` @ `80200fe` — D1 і D2: `trim()` дає порожню назву, `onSubmit` завершується до `createBooking`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1 і D2 — кількість документів = N.

### RUNTIME: TC-REQ-11.1.1.1 [API] — Максимальна довжина `description`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-192`, `backend/Neovercity.RoomBooking.Api/appsettings.json:27` @ `80200fe` — довжина рахується після `Trim()`, межа `> 1000`: D1 і D3 проходять, D2 → `DESCRIPTION_TOO_LONG`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D3 — `201`; D2 — `422 DESCRIPTION_TOO_LONG`.

### RUNTIME: TC-REQ-11.2.1.1 [DB] — Порожній `description` зберігається як `null`

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:177-186`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:139`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:16` @ `80200fe` — D1–D3 нормалізуються в `null`; атрибутів, що пропускають `null` під час запису, на полі немає.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** D1–D3 — `201`, `description` документа = `null`.
- **Фактичні імена полів у БД:** `_id`, `Description`.

### RUNTIME: TC-REQ-11.3.1.1 [API] — HTML і Markdown в описі у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:26` @ `80200fe` — опис проходить лише `Trim()` і перевірку довжини; HTML/Markdown не обробляється.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення. Кутові дужки в сирому JSON можуть бути екрановані як `\u003C`; порівнювати слід розпарсене значення.
- **Перевірити в runtime:** D1, D2 — `201`, `description` без змін.

### RUNTIME: TC-REQ-11.3.1.2 [DB] — HTML і Markdown в описі у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:80`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записується той самий рядок без перетворення HTML/Markdown.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** D1, D2 — `description` документа без змін.
- **Фактичні імена полів у БД:** `_id`, `Description`.

### RUNTIME: TC-REQ-12.1.1.1 [API] — `attendeeCount` нижче мінімуму

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-120` @ `80200fe` — `AttendeeCount < 1` → `ATTENDEE_COUNT_OUT_OF_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 ATTENDEE_COUNT_OUT_OF_RANGE`.

### RUNTIME: TC-REQ-12.2.1.1 [API] — `attendeeCount` понад місткість

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46` @ `80200fe` — 9 > місткість 8 → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED`.

### RUNTIME: TC-REQ-12.3.1.1 [API] — Місткість зменшено після заповнення форми

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:27`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:46`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:121-124`, `frontend/src/features/bookings/createValidation.ts:43-45` @ `80200fe` — клієнт перевіряє 6 за раніше завантаженою місткістю 8 і надсилає запит; сервер бере актуальну місткість 4 → `CAPACITY_EXCEEDED`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 CAPACITY_EXCEEDED` після зменшення місткості.

### RUNTIME: TC-REQ-12.4.1 [API] — `attendeeCount` на межах дозволеного діапазону

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:117-124` @ `80200fe` — значення 1 і 8 не потрапляють у жодну гілку помилки.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D2 — `201`.

### RUNTIME: TC-REQ-13.1.1.1 [API] — Кінець раніше за початок не переноситься на наступну дату

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:204-219` @ `80200fe` — тривалість = 10:00 − 11:00 = −60 хв → `INVALID_TIME_RANGE`; перенесення на наступну дату немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-13.2.1.1 [API] — Літній час: UTC у відповіді

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:28-29` @ `80200fe` — конвертація враховує літній час: 10:00/11:00 → 08:00Z/09:00Z.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.

### RUNTIME: TC-REQ-13.2.1.2 [DB] — Літній час: UTC у документі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — у документ записуються UTC-моменти 08:00Z/09:00Z.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** `startAt` = `2030-07-02T08:00:00Z`, `endAt` = `2030-07-02T09:00:00Z`.
- **Фактичні імена полів у БД:** `_id`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-13.4.1.1 [API] — Неправильний формат або неіснуючі дата/час

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:18-38`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:58-84`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:20-25` @ `80200fe` — строгі формати `yyyy-MM-dd` і `HH:mm` відхиляють D1–D6; `400 INVALID_REQUEST` формує сервіс, незалежно від середовища.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1–D6 — `400 INVALID_REQUEST`.

### RUNTIME: TC-REQ-13.5.1 [DB] — Часовий пояс пристрою не впливає на збережений час

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:110-112`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:82-83` @ `80200fe` — форма надсилає дату й час рядками без конвертації за поясом пристрою; сервер трактує їх у `Europe/Warsaw`.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** за `America/New_York` `startAt` = `2030-11-06T09:00:00Z`, `endAt` = `2030-11-06T10:00:00Z`.
- **Фактичні імена полів у БД:** `_id`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-14.1.1.1 [API] — Час не вирівняний на крок 15 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:208-212`, `backend/Neovercity.RoomBooking.Api/appsettings.json:24` @ `80200fe` — залишок від ділення на 15 ненульовий у D1 (обидва часи) і D2 (кінець) → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D2 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.2.1.1 [API] — Кінець дорівнює початку

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218` @ `80200fe` — тривалість 0 → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-14.3.1 [API] — Межі тривалості зустрічі

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:214-218`, `backend/Neovercity.RoomBooking.Api/appsettings.json:22-23` @ `80200fe` — межі включні: 30 (D1) і 240 (D3) проходять, 15 (D2) і 255 (D4) → `INVALID_TIME_RANGE`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D3 — `201`; D2, D4 — `422 INVALID_TIME_RANGE`.

### RUNTIME: TC-REQ-15.1.1.1 [API] — Початок у час відкриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`, `backend/Neovercity.RoomBooking.Api/appsettings.json:18` @ `80200fe` — 09:00 не менше за час відкриття → помилки немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.2.1.1 [API] — Кінець у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:237-245`, `backend/Neovercity.RoomBooking.Api/appsettings.json:19` @ `80200fe` — 18:00 не більше за час закриття → помилки немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`.

### RUNTIME: TC-REQ-15.3.1.1 [API] — Початок у час закриття

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:242-245` @ `80200fe` — початок 18:00 ≥ закриття → `OUTSIDE_OFFICE_HOURS`; перевірка інтервалу перед цим проходить (30 хв).
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 OUTSIDE_OFFICE_HOURS`.

### RUNTIME: TC-REQ-15.4.1 [API] — Дні тижня й робочі години

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:230-245` @ `80200fe` — субота й неділя (D1, D2) та вихід за години (D5, D6) → `OUTSIDE_OFFICE_HOURS`; п'ятниця й понеділок (D3, D4) проходять.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D2, D5, D6 — `422 OUTSIDE_OFFICE_HOURS`; D3, D4 — `201`.

### RUNTIME: TC-REQ-16.1.1.1 [API] — Мінімальний час до початку — 30 хвилин

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45` @ `80200fe` — D1: `startAt` 08:30Z не раніше за 08:30Z → проходить; D2: 08:30:00Z < 08:30:01Z → `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`. Годинник сервера має бути зафіксований: якщо він іде, D1 закономірно дасть `422`.

### RUNTIME: TC-REQ-16.2.1.1 [API] — Горизонт бронювання — 30 днів

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:265-269`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:58-62` @ `80200fe` — гранична дата: D1 і D2 — `2030-12-05`, D3 — `2030-12-06`; порівняння `>` пропускає 30-й день і відхиляє 31-й.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D3 — `201`; D2 — `422 OUTSIDE_BOOKING_WINDOW`.
- **Ризик поза умовами TC:** `nowUtc.AddDays(30)` додає 30 діб в UTC, а не 30 офісних дат. Якщо в межах горизонту переводять годинник, а запит надіслано близько опівночі за Варшавою, гранична дата зсувається на день. Приклад: за `2030-10-05T22:30:00Z` (офісна дата 2030-10-06) гранична дата буде `2030-11-04` замість `2030-11-05`, і 30-й день отримає `422`. У наборах TC переведення годинника немає; помітити можна запитом на 30-й день за вказаного часу.

### RUNTIME: TC-REQ-16.3.1.1 [API] — Вікно бронювання рахується за серверним часом

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`, `frontend/src/features/bookings/createValidation.ts:47-55` @ `80200fe` — вікно рахується за серверним `TimeProvider`; форма вікно не перевіряє й надсилає запит. 09:15 Варшави = 08:15Z < 08:30Z → `OUTSIDE_BOOKING_WINDOW`.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422 OUTSIDE_BOOKING_WINDOW` за годинника пристрою `07:00Z`.

### RUNTIME: TC-REQ-16.3.1.2 [DB] — Годинник пристрою не дає створити бронювання поза вікном

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:45-51`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:258-263`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — запит поза вікном завершується до `InsertAsync` незалежно від годинника пристрою.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-17.1.1.1 [API] — Суміжні інтервали тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — строгі порівняння `StartAt` раніше `endAt` і `EndAt` пізніше `startAt` не вважають суміжні інтервали D1, D2 перетином.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D2 — `201`.

### RUNTIME: TC-REQ-17.2.1.1 [API] — Той самий інтервал в іншій кімнаті

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-57` @ `80200fe` — пошук перетину обмежено `RoomId` запиту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201` для кімнати Q.

### RUNTIME: TC-REQ-17.4.1 [API] — Перетин із `Confirmed`-бронюванням тієї ж кімнати

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-72`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:53-61` @ `80200fe` — D1 і D2: інтервал 10:30–11:30 перетинається з X; власник у пошуку не враховується. Активних броней 0 і 1 — ліміт не спрацьовує раніше.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** D1, D2 — `409 ROOM_UNAVAILABLE`.

### RUNTIME: TC-REQ-18.6.1 [API] — Бронювання іншого користувача не входять у ліміт

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:40-44`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:53-54` @ `80200fe` — підрахунок обмежено `OwnerId` користувача сесії; для A він дає 0.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201` за 5 активних бронювань користувача B.

### RUNTIME: TC-REQ-19.1.1.1 [DB] — Документ створеного бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingDocument.cs:7-38`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:74-95`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` — один `InsertOneAsync`; `Id` — `Guid.NewGuid()`, той самий у відповіді; `OwnerId` із сесії; `TimeZone` = `Europe/Warsaw`, `Status` = `Confirmed`, `Version` = 1, `CancelledAt` = `null`; `CreatedAt` і `UpdatedAt` з одного `stamp`; часові поля мають тип `DateTime`.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** кроки 1–6, включно з REQ-19.2.1, REQ-19.5.1, REQ-19.6.1, REQ-19.7.1, REQ-19.8.1, REQ-19.9.1, REQ-19.10.1, REQ-19.12.
- **Додатково покриває:** REQ-19.2.1 [DB], REQ-19.5.1 [DB], REQ-19.6.1 [DB], REQ-19.7.1 [DB], REQ-19.8.1 [DB], REQ-19.9.1 [DB], REQ-19.10.1 [DB], REQ-19.12 [DB] — статус той самий.
- **Фактичні імена полів у БД:** `_id`, `OwnerId`, `TimeZone`, `Status`, `Version`, `CancelledAt`, `StartAt`, `EndAt`, `CreatedAt`, `UpdatedAt`.

### RUNTIME: TC-REQ-19.11.1.1 [DB] — Відхилений запит не записує документа

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:47-51`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — D1 (`TITLE_REQUIRED`) і D2 (`ROOM_UNAVAILABLE`) завершуються до `InsertAsync`.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1, D2 — указаний код, кількість = N.

### RUNTIME: TC-REQ-20.1.1.1 [UI] — Помилку показано біля відповідного поля `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/createValidation.ts:29-45`, `frontend/src/features/bookings/CreateBookingModal.tsx:94-98`, `frontend/src/features/bookings/CreateBookingModal.tsx:207`, `frontend/src/features/bookings/CreateBookingModal.tsx:229`, `frontend/src/features/bookings/CreateBookingModal.tsx:239`, `frontend/src/features/bookings/CreateBookingModal.tsx:338-348` @ `80200fe` — D1–D3 виявляє клієнтська валідація; помилка передається в `FieldError` відповідного поля.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача.
- **Перевірити в runtime:** D1 — біля «Назва зустрічі»; D2 — біля «Опис»; D3 — біля «Учасників».

### RUNTIME: TC-REQ-20.2.1.1 [API] — Автентифікація перевіряється раніше за структуру запиту

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:35`, `backend/Neovercity.RoomBooking.Api/Program.cs:39-43`, `backend/Neovercity.RoomBooking.Api/Features/Auth/AuthFeatureExtensions.cs:34-39` @ `80200fe` — авторизація виконується в middleware до читання тіла запиту.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `401`, а не `400`.

### RUNTIME: TC-REQ-20.3.1.1 [API] — Відповідь `409` не розкриває чужого бронювання

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:64-72`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:47-62` @ `80200fe` — відповідь `409` містить лише сталі `code`, `message` і `fieldErrors.startTime`; даних X у ній немає.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `409 ROOM_UNAVAILABLE`; у тілі немає даних бронювання X.

### RUNTIME: TC-REQ-20.4.1 [API] — Формат тіла помилки

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:130-136`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:68-71` @ `80200fe` — `ApiErrorResponse` містить `Code`, `Message`, `FieldErrors`; для порожньої назви `code` = `TITLE_REQUIRED`, `fieldErrors.title` заповнено.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `422` і три поля в тілі.

### RUNTIME: TC-REQ-21.7.1 [UI] — Відкриття форми зі сторінки «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:45-47`, `frontend/src/pages/BookingsPage.tsx:85-89`, `frontend/src/features/bookings/CreateBookingModal.tsx:77-79`, `frontend/src/features/bookings/CreateBookingModal.tsx:134` @ `80200fe` — клік ставить `formOpen` = true, після чого рендериться модалка «Нове бронювання».
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача. Напис на кнопці використовує символ «＋» (U+FF0B), а не «+»: це важливо для пошуку елемента за текстом.
- **Перевірити в runtime:** клік по кнопці відкриває форму.

### RUNTIME: TC-REQ-22.1.1.1 [UI] — Форма закривається з підтвердженням після `201`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:114`, `frontend/src/pages/BookingsPage.tsx:31-36`, `frontend/src/pages/BookingsPage.tsx:91-95` @ `80200fe` — після успішної відповіді `onCreated` закриває форму й показує toast «Бронювання створено ✓» на 3200 мс.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача.
- **Перевірити в runtime:** форма закрита, підтвердження показано (REQ-22.2.1).
- **Додатково покриває:** REQ-22.2.1 [UI] — статус той самий.

### RUNTIME: TC-REQ-22.3.1.1 [UI] — Нове бронювання з'являється у «Мої бронювання»

- **Перевірено по коду:** `frontend/src/pages/BookingsPage.tsx:31-36`, `frontend/src/pages/BookingsPage.tsx:57-82` @ `80200fe` — створене бронювання додається на початок списку в стані сторінки без перезавантаження.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача. Передумова TC — реалізований `RB-16`, якого в цій ревізії немає: список живе лише в стані сторінки, `GET /api/bookings` відсутній.
- **Перевірити в runtime:** після імплементації `RB-16` нове бронювання з'являється без перезавантаження.

### RUNTIME: TC-REQ-22.4.1.1 [UI] — Введені значення зберігаються після `409`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:115-129`, `frontend/src/features/bookings/CreateBookingModal.tsx:43-75` @ `80200fe` — гілка помилки змінює лише `fieldErrors`, `banner` і `pending`; `fields` скидаються тільки при відкритті форми.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача.
- **Перевірити в runtime:** після `409` усі сім полів зберігають введені значення.

### RUNTIME: TC-REQ-22.5.1 [UI] — Кнопка вимкнена під час запиту `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:101`, `frontend/src/features/bookings/CreateBookingModal.tsx:127-129`, `frontend/src/features/bookings/CreateBookingModal.tsx:142-149` @ `80200fe` — `pending` = true до запиту й false у `finally`; кнопка має `disabled={pending || …}`.
- **Чому статичного аналізу недостатньо:** видимий стан форми залежить від рендеру та дій користувача. Під час запиту напис змінюється на «Бронюю…», тож шукати кнопку слід не за текстом «Забронювати».
- **Перевірити в runtime:** кнопка вимкнена до отримання відповіді.

### RUNTIME: TC-REQ-23.1.1.2 [DB] — Невідоме поле: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Поле `foo` невідоме моделі запиту. Десеріалізація падає до виклику сервісу, тож `InsertAsync` не виконується в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-23.2.1.2 [DB] — Об'єкт у скалярному полі: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Об'єкт не десеріалізується в `Title` типу `string`. Десеріалізація падає до виклику сервісу, тож `InsertAsync` не виконується в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-23.3.1.2 [DB] — Дробовий `attendeeCount`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — `4.5` не десеріалізується в `AttendeeCount` типу `int`. Десеріалізація падає до виклику сервісу, тож `InsertAsync` не виконується в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-23.4.1.2 [DB] — Клієнтський `id`: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — Поля `id` у моделі запиту немає. Десеріалізація падає до виклику сервісу, тож `InsertAsync` не виконується в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** кількість документів = N.

### RUNTIME: TC-REQ-23.5.1.2 [DB] — Оператори MongoDB: документ не створюється

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingRequest.cs:5-21`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:94` @ `80200fe` — D1 — об'єкт замість рядка, D2 — невідомий ключ `$set`. Десеріалізація падає до виклику сервісу, тож `InsertAsync` не виконується в жодному середовищі.
- **Чому статичного аналізу недостатньо:** фактичний стан колекції `bookings` після запиту читанням коду не підтверджується.
- **Перевірити в runtime:** D1, D2 — кількість = N.

### RUNTIME: TC-REQ-24.1.1 [API] — Вільний текст із HTML або операторами у відповіді без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingResponse.cs:25-26` @ `80200fe` — D1–D3 — звичайні рядки: лише `Trim()` і перевірка довжини, без інтерпретації.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення. Порівнювати слід розпарсене JSON-значення: кутові дужки й лапки в сирому тілі можуть бути екрановані.
- **Перевірити в runtime:** D1–D3 — `201`, значення без змін.

### RUNTIME: TC-REQ-24.1.2 [DB] — Вільний текст із HTML або операторами у документі без змін

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:182-194`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-80`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingStore.cs:33-34` @ `80200fe` — рядки D1–D3 записуються як значення типізованого документа, а не як частина запиту до БД.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** D1–D3 — значення в документі без змін.
- **Фактичні імена полів у БД:** `_id`, `Title`, `Description`.

### RUNTIME: TC-REQ-27.1.1.1 [DB] — Приклад із тікета: збережені значення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:155`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Time/OfficeTime.cs:40-48`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:79-94` @ `80200fe` — назва обрізається до `Planning meeting`; 10:00/11:00 Варшави → 09:00Z/10:00Z.
- **Чому статичного аналізу недостатньо:** фактичний запис і збережене значення в MongoDB читанням коду не підтверджуються.
- **Перевірити в runtime:** `title`, `startAt`, `endAt` документа відповідають прикладу.
- **Фактичні імена полів у БД:** `_id`, `Title`, `StartAt`, `EndAt`.

### RUNTIME: TC-REQ-27.3.1 [API] — Приклад із тікета: успішне створення

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/CreateBookingService.cs:14-96`, `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingCreateValidation.cs:101-141` @ `80200fe` — дані прикладу проходять усі перевірки: 4 ≤ 8, 60 хв, вівторок у робочі години, старт через 60 хв, 0 активних броней.
- **Чому статичного аналізу недостатньо:** код і тіло відповіді формуються під час виконання запиту; статично підтверджено лише гілку рішення.
- **Перевірити в runtime:** `201`.

### RUNTIME: REQ-21.1.1 [UI] — В полі «Кімната» активна кімната «Рубін» місткістю 4 показана опцією «Рубін · 4 місць». Покриває також `REQ-9.1`. `⚠ неузгоджено`

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:187-191`, `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:33-39` @ `80200fe` — шаблон опції — «{назва} · {місткість} місць».
- **Чому статичного аналізу недостатньо:** назва й місткість надходять з API, опція рендериться динамічно.
- **Перевірити в runtime:** у списку є опція «Рубін · 4 місць».

### RUNTIME: REQ-21.6.1 [UI] — Форма «Нове бронювання» містить кнопки «Скасувати» та «Забронювати».

- **Перевірено по коду:** `frontend/src/features/bookings/CreateBookingModal.tsx:139-149` @ `80200fe` — «Скасувати» — сталий текст; напис другої кнопки — «Забронювати», коли `pending` = false.
- **Чому статичного аналізу недостатньо:** напис «Забронювати» залежить від стану `pending`.
- **Перевірити в runtime:** у відкритій формі є обидві кнопки.

### RUNTIME: REQ-26.1.1 [UI] — У Scalar для `POST /api/bookings` показано всі: summary, request schema, response schema, вимогу автентифікації, коди помилок `400`, `401`, `404`, `409`, `422` зі спільною схемою помилки `{code, message, fieldErrors}`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35`, `backend/Neovercity.RoomBooking.Api/Infrastructure/Errors/ApiErrorResponse.cs:3-6`, `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:41-56`, `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-69` @ `80200fe` — задано summary, `Accepts` із `CreateBookingRequest`, `Produces` для `201` і для `400/401/404/409/422` зі спільною `ApiErrorResponse`; вимога автентифікації додається трансформером.
- **Чому статичного аналізу недостатньо:** вміст Scalar генерується під час виконання, і лише в середовищі `Development`.
- **Перевірити в runtime:** у Scalar для `POST /api/bookings` показано всі перелічені елементи.

### RUNTIME: REQ-26.2 [API] — OpenAPI-специфікація містить операцію `POST /api/bookings`.

- **Перевірено по коду:** `backend/Neovercity.RoomBooking.Api/Features/Bookings/BookingFeatureExtensions.cs:21-35`, `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:15`, `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-68` @ `80200fe` — ендпоінт зареєстровано, виключень зі специфікації немає.
- **Чому статичного аналізу недостатньо:** документ OpenAPI генерується під час виконання, і лише в середовищі `Development`.
- **Перевірити в runtime:** специфікація містить `POST /api/bookings`.

### RUNTIME: REQ-26.3 [API] — Ендпоінт, яким форма «Нове бронювання» завантажує список кімнат, присутній в OpenAPI-специфікації.

- **Перевірено по коду:** `frontend/src/features/bookings/api.ts:39-41`, `backend/Neovercity.RoomBooking.Api/Features/Rooms/RoomFeatureExtensions.cs:17-24`, `backend/Neovercity.RoomBooking.Api/Infrastructure/OpenApi/OpenApiExtensions.cs:63-68` @ `80200fe` — форма викликає `GET /api/rooms`; ендпоінт зареєстровано, виключень зі специфікації немає.
- **Чому статичного аналізу недостатньо:** документ OpenAPI генерується під час виконання, і лише в середовищі `Development`.
- **Перевірити в runtime:** специфікація містить `GET /api/rooms`.

## Підсумки тестування коду:

### Підсумок проходження

| Статус | Тест-кейси (TC-REQ) | Структурні (REQ) | Усього |
| --- | ---: | ---: | ---: |
| PASS | 0 | 3 | 3 |
| FAIL | 21 | 1 | 22 |
| RUNTIME | 74 | 5 | 79 |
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
