# Проверка IP/доменов на спам листы

## Установка 
Клонируем репозиторий
```sh
git clone https://github.com/rickert157/checkDomainBlackList
```
```sh
cd checkDomainBlackList/
```
Ставим окружение
```sh
python3 -m venv venv
```
Ставим библиотеки(тут только селениум нужен из сторонних)
```sh
source venv/bin/activate
pip install selenium
```
## Запуск проверки
Создаем текстовый файл txt, например domains.txt, туда добавляем домены или IP серверов  
Примерное содержимое документа:
```sh
devtest.space
engineering.online
testdeb.com
digital.co
```
Передаем этот файл параметром
```sh
python3 checkDomains.py domains.txt
```
Вывод будет примерно такой
```sh
[1] domain.com
IP domain.com - OK
--------------------------------------------------

[2] domain.space
IP domain.space - OK
--------------------------------------------------

[3] domain.online
IP domain.online - OK
--------------------------------------------------
```

**ОК** - все ок, домен не находитсяв Ч/С  
**Отличные от OK результаты** - где-то в Ч/С  
Пример:
```sh
[1] spam.domain
-------------------------
| LISTED | s5h.net	|
-------------------------

IP: spam.domain - SPAM
```
Во второй колонке указан Ч/С, в котором перечислен домен/IP. Списки бывают разные, каждый отдельно надо уже смотреть
