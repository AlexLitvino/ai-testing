# `<PROJECT_KEY>-1234` — PR Summary

PR: `<URL Git-провайдера твого інстансу>/pull/318`
Бранча: `<PROJECT_KEY>-1234`-report-export-subscription → main
Змінених файлів: 10

## Змінені файли:

### Експорт звітів: підписка, ліміт, 403

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| modules/reports/reports.constants.js | конфіг/константи | Додано `PRO_MONTHLY_EXPORT_LIMIT = 20` (місячний ліміт експортів для Pro) і `EXPORT_LIMIT_MESSAGE = 'Monthly export limit reached'`; обидві константи додано до `module.exports`. |
| modules/reports/reports.service.js | сервіс/бізнес-логіка | Додано функцію `exportReport({ userId, format })`: через `isActiveSubscription` перевіряє активну підписку (інакше повертає `{ failed, reason: 'subscription_required' }`); для тарифу Pro перевірка ліміту `PRO_MONTHLY_EXPORT_LIMIT` розташована після виклику запуску експорту і повертає `{ failed, reason: 'limit_reached' }`, для Enterprise ліміт не застосовується; після успішного експорту викликає `incrementMonthlyExportCount(userId)`. Повертає `{ ok: true, fileKey }` або об'єкт відмови. На гілці вичерпаного ліміту (`limit_reached`) викликає `auditLog.write({ event: 'limit_reached', userId })`. Функція експортована з модуля. |
| modules/reports/reports.controller.js | API/контролер | У хендлері `POST /api/reports/export` розгалужено результат `exportReport`: `subscription_required` → `403 Subscription required`; `limit_reached` → відповідь із текстом `EXPORT_LIMIT_MESSAGE` без запуску експорту; інші помилки сервісу загорнуто в generic-відповідь. |
| modules/reports/reports.test.js | тест | Новий файл, 12 тестів на `exportReport` та хендлер експорту: межа 20/21 для Pro, Enterprise без ліміту, `403` без підписки, інкремент лічильника, приховування сирих помилок. |

### Перевірка статусу підписки

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| modules/subscription/subscription.service.js | сервіс/бізнес-логіка | Додано функцію `isActiveSubscription(user)`: статуси `trial` і `paid` вважаються активною підпискою, решта — ні. Функція експортована й використовується в `reports.service.js`. |

### Модель — лічильник експортів

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| models/User.js | модель (Mongoose schema) | Додано два поля до схеми: `monthly_export_count` (Number, default 0) і `monthly_export_period` (String, формат `YYYY-MM`, default null) — облік кількості експортів за поточний календарний місяць. |

### Frontend — кнопка та підказка

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| src/components/reports/ExportButton.jsx | компонент | Кнопка **Експорт в PDF** рендериться завжди; переходить у `disabled`, коли підписка неактивна; клік по деактивованій кнопці показує підказку з посиланням на сторінку оформлення підписки; при кліку надсилає аналітичну подію `analytics.track('export_click')`. |
| src/components/reports/ExportButton.module.css | стиль | Додано стилі станів `disabled` кнопки та контейнера підказки (tooltip). |

### i18n

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| src/i18n/en.json | i18n | Додано ключі `reports.export.limitReached` = `"Monthly export limit reached"` і текст підказки для деактивованої кнопки експорту. |

### Залежності

| Файл | Категорія | Що змінено |
|------|-----------|-----------|
| package-lock.json | lock-файл (SKIP) | **SKIP** — lock-файл `package-lock.json`; diff не читався. Вміст не аналізувався; призначення окремих змін не підтверджено. |

## Обмеження аналізу:

- `package-lock.json` — lock-файл: diff не читався; перелік змінених файлів повний (10), але вміст lock-файлу не аналізувався.
