# Telegram-бот для заявок (Без Google Cloud, деплой на Railway)

Этот бот собирает заявки и отправляет их в Google Sheets через простой Webhook (Google Apps Script), без сложных настроек сервисных аккаунтов.

## Шаг 1: Настройка Google Sheets (3 минуты)
1. Создайте новую таблицу в [Google Sheets](https://sheets.google.com).
2. В первой строке напишите заголовки: `Имя` (A1), `Контакт` (B1), `Запрос` (C1).
3. В меню сверху нажмите **Расширения** -> **Apps Script**.
4. Удалите весь код и вставьте этот:
   ```javascript
   function doPost(e) {
     var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
     var data = JSON.parse(e.postData.contents);
     sheet.appendRow([data.name, data.contact, data.request]);
     return ContentService.createTextOutput("Success").setMimeType(ContentService.MimeType.TEXT);
   }
   ```
5. Нажмите **Сохранить** (иконка дискеты).
6. Нажмите **Начать развертывание** (Deploy) -> **Новое развертывание**.
7. Выберите тип: **Веб-приложение** (Web app).
8. В поле "У кого есть доступ" выберите **Все** (Anyone).
9. Нажмите **Начать развертывание**. Google попросит дать разрешения — согласитесь (Advanced -> Go to script).
10. Скопируйте **URL веб-приложения** (Web app URL). Это ваш `GOOGLE_SCRIPT_URL`.

## Шаг 2: Настройка Telegram (2 минуты)
1. Напишите [@BotFather](https://t.me/BotFather) в Telegram, отправьте `/newbot` и создайте бота. Скопируйте **Токен**.
2. Напишите [@userinfobot](https://t.me/userinfobot), чтобы узнать свой **Telegram ID** (только цифры).

## Шаг 3: Запуск на Railway (5 минут)
1. Зарегистрируйтесь на [Railway.app](https://railway.app/) (можно через GitHub).
2. Нажмите **New Project** -> **Deploy from GitHub repo** (предварительно загрузите эти файлы в свой приватный репозиторий на GitHub).
   *Альтернатива:* Если не хотите GitHub, установите [Railway CLI](https://docs.railway.app/guides/cli) на компьютер, откройте папку с ботом в терминале и напишите `railway up`.
3. В Railway откройте ваш проект, перейдите во вкладку **Variables** (Переменные).
4. Добавьте три переменные:
   - `BOT_TOKEN` = ваш токен от BotFather
   - `ADMIN_ID` = ваш Telegram ID
   - `GOOGLE_SCRIPT_URL` = ссылка из шага 1
5. Перейдите во вкладку **Settings** -> **Deploy** и убедитесь, что Railway сам нашел `Procfile` и `requirements.txt`.
6. Бот запустится автоматически!

Готово. Напишите вашему боту `/start`, и данные появятся в таблице.
