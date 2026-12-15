# Аудит каталога студенческих привилегий

Дата проверки: 15.12.2026. Проверялись публичные условия программ. **Личная активация ни по одной карточке не проводилась**: аккаунты не создавались, документы не отправлялись.

## Итоги

| Показатель | Было | Стало |
|---|---:|---:|
| Карточки | 47 | 43 |
| Категории | 6 | 7 |
| Регионы | 2 | 1 |
| Временные буквенные логотипы | 14 | 0 |
| Карточки без источников и даты проверки | 7 | 0 |
| Карточки без суммы в пояснении к цене | 38 | 15 |
| Тесты каталога | 0 | 60 |

- Обновлены казахские тексты: 43 карточек; русские и английские тексты переписаны вместе с ними.
- Переписаны инструкции: 43 карточек. Число и порядок шагов совпадают на трёх языках.
- Изменены пояснения к цене: 43 карточек. Изменены основные ссылки: 6 карточек.
- Перенесены в другую категорию: 23 карточек.
- Заменены логотипы: 14 временных на официальные, ещё 4 исправлены (Azure, Microsoft 365, Figma, BrowserStack).

## Что изменено в структуре

- **Дубли.** GitHub Pro и GitHub Codespaces входят в один студенческий статус, поэтому объединены с GitHub Student Pack. MongoDB Atlas и сертификация MongoDB получаются на одной странице и тоже объединены.
- **Категории.** Справа в строке списка приложение показывало отдельное поле `kind`: «Подписка», «Набор сервисов» и другие. Эти подписи не совпадали с фильтром сверху. Поле убрано, и приложение само подставляет название категории. Это работает и в уже выпущенных версиях.
- **Состав категорий.** Вместо одиночных разделов («Инженерия», «Офисные инструменты», «Домены») сделано семь категорий, в каждой не меньше двух предложений.
- **Регионы.** В разделе «В Алматы» лежали электронные библиотеки университета. Это онлайн-ресурсы с входом из сети кампуса, а не места в городе. Раздел убран; переключатель появится снова, когда будут проверенные предложения с адресом.
- **Скрытые условия.** Приложение не показывает поля `duration`, `renewal`, `verification` и `restrictions`. Теперь сборка добавляет их в видимые списки, а `expiresAt` передаёт как `until`.

## Карточки

Статус: «да» означает, что это указано официально; «зависит от проверки» означает, что решение принимает сервис. Ни один статус не означает, что активация проверена лично.

| Сервис | Найденная проблема | Что исправлено | Источники | Статус |
|---|---|---|---|---|
| GitHub Student Pack | Нет сроков и условий; три карточки GitHub повторяли друг друга; условия Copilot устарели | Pro и Codespaces включены сюда, указаны лимиты и Copilot Student | [1](https://education.github.com/pack), [2](https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student), [3](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [4](https://docs.github.com/en/billing/reference/product-usage-included), [5](https://docs.github.com/en/copilot/concepts/billing/individual-plans), [6](https://github.com/pricing) | Казахстан: да; Satbayev: зависит от проверки |
| JetBrains | Старая ссылка; не указан пробный статус AI Pro и скидка после выпуска | Новый адрес, способы проверки, срок, ограничения | [1](https://www.jetbrains.com/academy/student-pack/), [2](https://sales.jetbrains.com/hc/en-gb/articles/207241195-Do-you-offer-free-educational-licenses-for-students-and-teachers), [3](https://github.com/JetBrains/swot) | Казахстан: да; Satbayev: да |
| Microsoft 365 | Обещаны возможности без привязки к лицензии; логотип Microsoft вместо продукта | Описаны A1, лимит OneDrive до 100 ГБ, отдельный логотип | [1](https://www.microsoft.com/education/products/office), [2](https://www.microsoft.com/en-us/education/products/microsoft-365-storage-options), [3](https://satbayev.university/en/inner-services) | Казахстан: да; Satbayev: да |
| Figma | Устаревшие условия ИИ, нет срока и обычной цены | Professional на 1 год, SheerID, лимит ИИ-кредитов | [1](https://www.figma.com/education/), [2](https://help.figma.com/hc/en-us/articles/360041061214-Figma-for-Education-eligibility-application-and-verification), [3](https://www.figma.com/pricing/) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Autodesk | Нет сроков загрузки документов и продления | 14 дней на документы, продление за 30 дней, хранение файлов | [1](https://www.autodesk.com/education/edu-software/overview), [2](https://www.autodesk.com/support/account/education/students-educators/get-started), [3](https://www.autodesk.com/support/account/education/students-educators/renew) | Казахстан: да; Satbayev: зависит от проверки |
| Microsoft Azure | Логотип Microsoft вместо Azure; нет последствий окончания кредита | $100 на 12 месяцев, остановка сервисов, свой логотип | [1](https://azure.microsoft.com/en-us/free/students/), [2](https://learn.microsoft.com/en-us/azure/education-hub/about-azure-for-students) | Казахстан: да; Satbayev: зависит от проверки |
| Notion | Неверно: «Education Plus», нет лимита файлов | Education Plan, 10 ГБ, WHED, запрет возврата с платного плана | [1](https://www.notion.com/product/notion-for-education), [2](https://www.notion.com/help/notion-for-education), [3](https://www.notion.com/pricing) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| IEEE Xplore | Английские подписи в русской карточке, общий шаблон шагов | Доступ по сети вуза, что означает замок | [1](https://library.satbayev.university/ru/resources), [2](https://library.satbayev.university/ru/instructions), [3](https://ieeexplore.ieee.org/) | Казахстан: да; Satbayev: да |
| Scopus | Не сказано, что это не полные тексты | Добавлено ограничение и признак успешного входа | [1](https://library.satbayev.university/ru/resources), [2](https://library.satbayev.university/ru/instructions), [3](https://www.scopus.com/) | Казахстан: да; Satbayev: да |
| Web of Science | Общий шаблон шагов | Профиль, выбор Core Collection, ограничение по текстам | [1](https://library.satbayev.university/ru/resources), [2](https://library.satbayev.university/ru/instructions), [3](https://www.webofscience.com/) | Казахстан: да; Satbayev: да |
| Лань | Временный логотип, неточный адрес входа | Официальный логотип, регистрация кабинета | [1](https://library.satbayev.university/ru/resources), [2](https://library.satbayev.university/ru/instructions), [3](https://e.lanbook.com/) | Казахстан: да; Satbayev: да |
| IPR SMART | Временный логотип; ссылка библиотеки на инструкцию отвечает 404 | Официальный логотип, путь через библиотеку | [1](https://library.satbayev.university/ru/resources), [2](https://www.iprbookshop.ru/) | Казахстан: да; Satbayev: да |
| Wiley Online Library | Временный логотип; материалы библиотеки 2022 года | Официальный логотип, предупреждение о давности списка | [1](https://library.satbayev.university/ru/resources), [2](https://onlinelibrary.wiley.com/) | Казахстан: да; Satbayev: да |
| Эпиграф | Временный логотип; не описан промокод | Порядок получения промокода без публикации самого кода | [1](https://library.satbayev.university/ru/resources), [2](https://elib.kz/) | Казахстан: да; Satbayev: да |
| Overleaf | Цена в евро не та, что видит Казахстан | $98/год или $13/мес., сравнение со Standard | [1](https://www.overleaf.com/user/subscription/plans?period=annual&plan=student) | Казахстан: да; Satbayev: зависит от проверки |
| Obsidian | В заголовок попала цена early bird, с которой скидка не складывается | Sync $3/мес. или $28,80/год, Plus и Publish отдельно | [1](https://obsidian.md/help/discounts), [2](https://obsidian.md/pricing), [3](https://obsidian.md/sync) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Asana | Не хватало риска платного продления в шагах | 12 месяцев, карта, цена после льготы | [1](https://asana.com/industry/students), [2](https://asana.com/pricing) | Казахстан: да; Satbayev: зависит от проверки |
| 1Password | Неверный цвет, нет цены после льготы | 2 года, один раз, регион данных, обычная цена | [1](https://1password.com/developers/students), [2](https://1password.com/pricing/personal) | Казахстан: да; Satbayev: зависит от проверки |
| Termius | Шаблонные шаги | Точная кнопка, обычная цена | [1](https://termius.com/education), [2](https://termius.com/pricing) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Bootstrap Studio | Временный логотип; смешаны два способа получения | GitHub и учебная почта описаны отдельно | [1](https://bootstrapstudio.io/student-pack), [2](https://bootstrapstudio.io/pages/student-license), [3](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| BrowserStack | Цветной логотип закрашивался одним цветом; противоречие по составу | Логотип исправлен, обещан только Automate Mobile | [1](https://www.browserstack.com/github-students), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| TestMu AI | Временный логотип | Официальный логотип, состав плана Live | [1](https://www.testmuai.com/github-students/), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| MongoDB | Две карточки одного предложения; не указаны карта и 90 дней | Кредит и экзамен в одной карточке | [1](https://www.mongodb.com/students), [2](https://learn.mongodb.com/pages/mongodb-associate-developer-exam) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Heroku | Менее точная ссылка, нет судьбы остатка | 24 месяца, $312, карта, что не покрывает кредит | [1](https://www.heroku.com/github-students/), [2](https://www.heroku.com/github-students/signup), [3](https://www.heroku.com/pricing/) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Camber | Временный логотип, нет лимитов | 40 часов, 50 ГБ, 50 сообщений | [1](https://www.cambercloud.com/github-student-pack), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Datadog | Неполные лимиты | Лимиты, только US5, возможность продления | [1](https://studentpack.datadoghq.com/), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Sentry | Противоречие по продлению скрыто | 1 год, противоречие указано в карточке | [1](https://www.sentry.help/en/articles/13965064-do-i-qualify-for-a-sponsored-account), [2](https://sentry.io/pricing/), [3](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| New Relic | Описана самостоятельная активация, которая закрыта | Путь через обращение в поддержку | [1](https://docs.newrelic.com/docs/accounts/accounts-billing/account-setup/student-program/), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Sketch | Нет цены и срока проверки | 1 год, Mac, 2–3 дня, Казахстан в списке | [1](https://www.sketch.com/store/education/), [2](https://www.sketch.com/support/subscriptions/education/whats-an-education-plan/), [3](https://www.sketch.com/pricing/) | Казахстан: да; Satbayev: зависит от проверки |
| Icons8 | Нет обычной цены | 3 месяца, цена после | [1](https://icons8.com/github-students), [2](https://icons8.com/pricing) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| IconScout | Временный логотип | Официальный логотип, 60 иконок в месяц, что не входит | [1](https://iconscout.com/github-students), [2](https://help.iconscout.com/how-can-i-get-a-student-plan) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Visme | Временный логотип; ссылка на общий каталог | Официальный логотип, найдена отдельная страница | [1](https://www.visme.co/github-students/), [2](https://www.visme.co/pricing/) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| DataCamp | Шаблонные шаги | Та же почта, один раз, без карты | [1](https://www.datacamp.com/github-students), [2](https://support.datacamp.com/en-us/articles/17598830-how-to-get-3-months-of-free-access-to-datacamp-with-github-student-benefits) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Educative | Неверный цвет | 70+ курсов, «Claim Offer», где искать курсы | [1](https://www.educative.io/github-students), [2](https://www.educative.io/unlimited) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Boot.dev | Временный логотип, нет обычной цены | Официальный логотип, цена для Казахстана | [1](https://education.github.com/pack), [2](https://github.com/orgs/community/discussions/193652), [3](https://www.boot.dev/pricing) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Master.dev | Временный логотип | Официальный логотип, региональная цена | [1](https://master.dev/welcome/github-student-developers/), [2](https://master.dev/join/) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Scrimba | Неверный цвет, нет цены | 1 месяц, точные подписи при оформлении | [1](https://scrimba.helpscoutdocs.com/article/46-how-do-i-access-the-student-github-free-access), [2](https://scrimba.com/our-pricing) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Codédex | Временный логотип | Официальный логотип, сокращение срока с 01.11.2026 | [1](https://www.codedex.io/blog/github-student-developer-pack-update), [2](https://education.github.com/pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Microsoft Certification | Не показано, что скидка для Казахстана не опубликована | Цена помечена как неизвестная, указано где её увидеть | [1](https://learn.microsoft.com/en-us/credentials/certifications/student-discounts), [2](https://learn.microsoft.com/en-us/credentials/certifications/frequently-asked-questions) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Name.com | Временный логотип, не описан порядок промокода | Официальный логотип, зоны, порядок оформления | [1](https://www.name.com/partner/github-students), [2](https://www.name.com/support/articles/360036364834-signing-up-for-github-student-developer-pack) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| .TECH | Временный логотип | Официальный логотип, цена продления отмечена как неизвестная | [1](https://get.tech/github-student-developer-pack), [2](https://get.tech/legal) | Казахстан: зависит от проверки; Satbayev: зависит от проверки |
| Spotify | Не было сравнения и повторной проверки | $2,49 вместо $4,99, до 4 лет | [1](https://www.spotify.com/kz-ru/student/), [2](https://www.spotify.com/kz-ru/premium/), [3](https://support.spotify.com/kz-ru/article/premium-student/) | Казахстан: да; Satbayev: зависит от проверки |
| YouTube Premium | Цена взята со сторонних сайтов | Официальные 1 580 ₸ и 2 700 ₸, сторонние источники убраны | [1](https://www.youtube.com/premium/student), [2](https://support.google.com/youtube/answer/9158808) | Казахстан: да; Satbayev: зависит от проверки |

## Убранные карточки

| Сервис | Причина |
|---|---|
| Reaxys | Есть в архивных копиях страницы библиотеки от 09.11.2025 и 11.08.2026, но сейчас отсутствует на русской, казахской, английской и главной страницах. Вернуть можно после подтверждения библиотеки. |
| GitHub Pro | Объединён с GitHub Student Pack |
| GitHub Codespaces | Объединён с GitHub Student Pack |
| Сертификация MongoDB | Объединена с MongoDB |

У пользователей, сохранивших убранные карточки, закладка на них исчезнет.

## На чём основан статус Satbayev University

- В поиске организаций SheerID по Казахстану есть «Сәтбаев Университеті (Almaty)» и «Satbayev University». Отдельная программа всё равно может ограничить список вузов.
- Домен университета есть в открытом списке учебных доменов [JetBrains/swot](https://github.com/JetBrains/swot).
- Аккаунты Microsoft перечислены среди [внутренних сервисов](https://satbayev.university/en/inner-services) университета.
- Научные базы перечислены на [странице библиотеки](https://library.satbayev.university/ru/resources). Вход с кампуса не проверялся.

## Противоречия в источниках

- **BrowserStack:** на своём сайте Live и Automate Mobile, в GitHub Pack только Automate Mobile.
- **Sentry:** справка Sentry пишет, что план не продлевается, GitHub пишет, что можно продлить.
- **Datadog и New Relic:** фиксированный срок в одном месте и «пока вы студент» в другом.
- **Heroku:** актуальная страница обещает 24 месяца, одна старая статья справки 12.
- **Bootstrap Studio:** 1 год по учебной почте, «пока вы студент» через GitHub.
- **Библиотека:** на разных страницах указаны разные кабинеты, поэтому в карточках только почта.

## Требует личной проверки

- Активация через SheerID, GitHub Education, Goodstack и учебную почту Notion.
- Какая лицензия Microsoft 365 подключена: от неё зависят программы для компьютера и объём OneDrive.
- Нужна ли карта и есть ли автопродление: Camber, .TECH, Name.com, Icons8, IconScout, Sketch, Visme, BrowserStack, Datadog, New Relic, Sentry, Termius, TestMu AI, Boot.dev, Codédex, Educative, Scrimba, 1Password.
- Доступ к научным базам из сети университета и состав подписок.
- Цена экзаменов Microsoft для Казахстана и цена второго года домена .TECH.

## Ссылки

Проверено 87 адресов, подтверждённых ошибок 404 нет. Закрыты для автоматической проверки или отвечали нестабильно: IconScout, Scopus, Wiley, DataCamp, IEEE Xplore, Microsoft и Azure. Это не считается закрытием программы. Предложения Boot.dev и Codédex открываются только после входа в GitHub, поэтому их основная ссылка ведёт в каталог Pack.

## Проверка приложения

Каталог разобран кодом приложения: показаны все 43 карточки. Во временном тесте Flutter отрисованы список и страницы всех карточек на русском, казахском и английском, в светлой и тёмной теме, при ширине 320 и 390. Переполнений нет, описания в списке при ширине 390 не обрезаются. Логотипы загружались с локального сервера. Код приложения не менялся.

Не проверялось: настоящий телефон, переходы по кнопкам и обновление каталога из опубликованной ветки.

## Ограничения

- Boot.dev и Codédex публикуют логотип только как растровое изображение, поэтому используются официальные PNG.
- Синий знак IEEE в тёмной теме малоконтрастен: это официальный цвет.
- Встроенная в приложение копия каталога содержит только семь карточек. Без сети при первом запуске видны они, со старыми текстами.
- Строка «Источник: официальный сайт …» в карточках научных баз ведёт на страницу библиотеки. Исправляется только в приложении.
- Цены и условия действительны на дату проверки.
