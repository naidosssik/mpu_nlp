# Домашнее задание № 2 — Large Language Models

Микросервис на Python/FastAPI проксирует запросы к OpenAI-совместимому API. Используется метод chat.completions.create из семинара.

## Запуск в Windows PowerShell

Установите и запустите Docker Desktop и Ollama. Если Ollama уже установлен, проверьте список моделей командой `ollama list`. Для экономии ресурсов можно использовать небольшую модель:

```powershell
ollama pull qwen2.5:0.5b
Copy-Item .env.example .env
```

Если модель уже скачана, укажите её точное имя в MODEL файла .env. Для другого OpenAI-совместимого сервера измените BASE_URL, API_KEY и MODEL. Для локального Ollama вне Docker адрес будет http://localhost:11434/v1. В контейнере Docker Desktop используется host.docker.internal вместо localhost.

```powershell
docker build -t ml-llm-proxy .
docker run --rm --name llm-proxy -p 5555:5555 --env-file .env ml-llm-proxy
```

В другом окне PowerShell:

```powershell
$body = @{query='почему трава зелёная'} | ConvertTo-Json
Invoke-RestMethod -Uri http://localhost:5555/ask -Method Post -ContentType 'application/json; charset=utf-8' -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
```

Также можно открыть http://localhost:5555/docs и выполнить POST /ask через Swagger UI.

В Bash:

```bash
curl -X POST http://localhost:5555/ask -H 'Content-Type: application/json' -d '{"query":"почему трава зелёная"}'
```

Ожидаемый формат (пример, не результат реального запуска модели):

```json
{"answer":"Трава зелёная благодаря хлорофиллу."}
```

Пустой запрос — 422, отсутствующая конфигурация — 503, ошибка модели — 502, тайм-аут — 504.

## Публикация

Создайте пустой публичный репозиторий GitHub, откройте PowerShell в папке проекта:

```powershell
git init
git add .
git commit -m "Complete ML homework 02"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ml-homework-02.git
git push -u origin main
```

Замените YOUR_USERNAME на свой логин. Сдайте ссылку на репозиторий. Не публикуйте .env с настоящим ключом. Dockerfile должен находиться в корне.
