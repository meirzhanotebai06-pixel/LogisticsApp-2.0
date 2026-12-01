# Настройка рабочего пространства LogisticsApp

## Репозиторий

Рекомендуемое имя репозитория: `LogisticsApp`.

Перед публикацией необходимо убедиться, что в историю Git не попали `Secrets.plist`, каталоги сборки, пользовательские данные Xcode и другие локальные файлы. Эти пути уже добавлены в `.gitignore`.

## Типы задач

В GitHub Projects создайте поле `Type` со значениями:

- `Epic` — крупный пользовательский или технический результат;
- `Feature` — новая возможность приложения;
- `User Story` — ценность для конкретной роли;
- `Task` — техническая или организационная работа;
- `Bug` — дефект существующего поведения;
- `Research` — исследование с зафиксированным выводом;
- `Documentation` — изменение документации.

## Статусы

Настройте поле `Status`:

| Статус | Назначение | Условие перехода дальше |
|---|---|---|
| Backlog | Идея или работа без решения о ближайшем выполнении | Есть ценность, описание и владелец приоритета |
| Ready | Задача готова к взятию в работу | Есть критерии приемки, размер и зависимости |
| In Progress | Работа выполняется | Создана ветка и назначен исполнитель |
| Review | Открыт pull request | Автопроверки завершены, назначен reviewer |
| Testing | Изменение проверяется по критериям приемки | Проверены основной и ошибочный сценарии |
| Done | Результат принят и документация обновлена | Выполнен Definition of Done |
| Blocked | Продолжение невозможно из-за зависимости или решения | Указаны причина, ответственный и следующий шаг |

## Кастомные поля

| Поле | Тип | Значения или формат |
|---|---|---|
| Type | Single select | Epic, Feature, User Story, Task, Bug, Research, Documentation |
| Priority | Single select | P0 Critical, P1 High, P2 Medium, P3 Low |
| Component | Single select | Auth, Client, Driver, Orders, Tracking, Maps, Vehicle Docs, Supabase, UX, Documentation |
| Size | Single select | XS, S, M, L, XL |
| Iteration | Iteration | Двухнедельные итерации |
| Risk | Single select | Low, Medium, High |
| Target date | Date | Плановая дата завершения |

Исполнитель и связи с pull request используются как стандартные поля GitHub.

## Представления доски

1. **Delivery board** — Board, группировка по `Status`, фильтр по текущей итерации.
2. **Backlog** — Table, сортировка сначала по `Priority`, затем по `Size`.
3. **Roadmap** — Roadmap, группировка по `Epic`, отображение `Target date`.
4. **Risks** — Table, фильтр `Risk:High` или `Status:Blocked`.

## Автоматизация

Включите стандартные workflows GitHub Projects:

- новый issue добавляется в проект со статусом `Backlog`;
- при открытии pull request связанная задача переходит в `Review`;
- при объединении pull request связанная задача переходит в `Done`;
- закрытая без выполнения задача архивируется только после указания причины.

## Метки репозитория

Создайте labels:

- `type:feature`, `type:bug`, `type:task`, `type:research`, `type:docs`;
- `priority:P0`, `priority:P1`, `priority:P2`, `priority:P3`;
- `component:auth`, `component:orders`, `component:tracking`, `component:supabase`, `component:maps`;
- `risk:high`, `blocked`, `security`.

## Порядок запуска пространства

1. Опубликовать локальный репозиторий на GitHub.
2. Создать Project и добавить поля из этой инструкции.
3. Создать четыре представления доски.
4. Перенести задачи из [начального бэклога](INITIAL-BACKLOG.md) в GitHub Issues.
5. Заполнить поля каждой задачи и распределить ближайшие работы по итерации.
6. Добавить URL репозитория и Project в `README.md`.
7. Открыть ссылки в режиме без авторизации или предоставить преподавателю доступ.

После выполнения этих шагов пространство будет настроено под LogisticsApp, а не оставлено в состоянии GitHub по умолчанию.

