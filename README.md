# Практика и ДЗ №9. Криптография и TLS

Нужны Python 3 и OpenSSL. Сторонние библиотеки Python не нужны.

## Хеши

```bash
python hashes.py
```

## Сертификат

В архиве есть публичный сертификат из проверки. Закрытый ключ не передаётся. Перед запуском создайте собственную пару (команда заменит cert.pem):

```bash
openssl req -x509 -newkey rsa:2048 -nodes -sha256 -days 365 -keyout key.pem -out cert.pem -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" -addext "basicConstraints=critical,CA:FALSE" -addext "keyUsage=critical,digitalSignature,keyEncipherment" -addext "extendedKeyUsage=serverAuth"
openssl x509 -in cert.pem -noout -text
```

В Linux ограничьте доступ к ключу: `chmod 600 key.pem`. Не публикуйте его.

## HTTPS-сервер

```bash
python server.py
```

В другом терминале:

```bash
openssl s_client -connect 127.0.0.1:8443 -servername localhost -verify_hostname localhost -CAfile cert.pem -verify_return_error -brief
curl --cacert cert.pem https://localhost:8443/
```

Сервер отвечает `HTTPS server works`. Для выхода из s_client нажмите Ctrl+C. Остановка сервера — Ctrl+C. В Windows можно использовать `curl.exe` и `python` или `py`.

## Проверка сайта

```bash
openssl s_client -connect d3e1pisgtqaqt2.cloudfront.net:443 -servername d3e1pisgtqaqt2.cloudfront.net -verify_hostname d3e1pisgtqaqt2.cloudfront.net -verify_return_error -showcerts
```

Проверка требует интернета и настроенного доверенного хранилища OpenSSL. Для вывода срока конечного сертификата в Linux:

```bash
openssl s_client -connect d3e1pisgtqaqt2.cloudfront.net:443 -servername d3e1pisgtqaqt2.cloudfront.net -verify_hostname d3e1pisgtqaqt2.cloudfront.net -verify_return_error </dev/null | openssl x509 -noout -subject -issuer -dates
```

Результаты аудита в отчёте взяты из опубликованной проверки SSL Labs от 23.11.2026; прямой доступ к сайту в среде выполнения отсутствовал. Сертификат сайта может измениться.
