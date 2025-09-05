# Screen Q&A iOS (SwiftUI + ReplayKit + Vision)

Это iOS-версия: кнопка запуска записи экрана через ReplayKit, расширение Broadcast Upload обрабатывает кадры, делает OCR (Vision), извлекает вопросы и получает ответы от OpenAI. Ответы сохраняются в App Group, а приложение отображает их в полупрозрачном окне.

## Что будет
- Приложение SwiftUI (`ScreenQAApp`) с кнопкой «Начать трансляцию экрана» (ReplayKit `RPSystemBroadcastPickerView`).
- Broadcast Upload Extension (`ScreenQABroadcast`) – принимает кадры, OCR через `Vision`, вопросы → ответы через OpenAI.
- Общий модуль `ScreenQAShared` – извлечение вопросов, OpenAI-клиент, хранилище в App Group.

## Требования
- Xcode 15+
- iOS 16+
- Аккаунт разработчика Apple (для запуска на устройстве)

## Настройка проекта
1) Создайте новый Xcode проект:
- iOS → App → Product Name: ScreenQAApp, Interface: SwiftUI, Language: Swift.
- Включите `Use Core Data` – не требуется. Оставьте выключенным.

2) Добавьте App Group:
- В Signing & Capabilities добавьте `App Groups`.
- Создайте группу, например: `group.com.example.screenqa`.
- Включите ту же App Group для приложения и для расширения (после его создания).

3) Добавьте Broadcast Upload Extension:
- File → New → Target → iOS → Broadcast Upload Extension.
- Product Name: ScreenQABroadcast.
- Включите ту же команду разработчика/Team.
- В Capabilities расширения добавьте `App Groups` и включите вашу группу.

4) Добавьте в проект файлы из папок:
- `ios/ScreenQAApp/*.swift` – в таргет приложения
- `ios/ScreenQAShared/*.swift` – в оба таргета (App и Extension)
- `ios/ScreenQABroadcast/SampleHandler.swift` – в таргет расширения

5) Константа App Group:
- В `SharedConstants.swift` замените `group.com.example.screenqa` на вашу фактическую App Group.

6) OpenAI API Key:
- Запустите приложение на устройстве, откройте `Settings` во вкладке приложения, введите ключ API и сохраните. Ключ попадёт в `UserDefaults(suiteName: appGroup)`, откуда расширение его прочитает.

7) Разрешения и ограничения:
- Расширение работает только во время активной трансляции экрана (ReplayKit). Обычно пользователь запускает её через кнопку в приложении (Broadcast Picker) или через Центр управления.
- Оверлей поверх других приложений в iOS недоступен, поэтому ответы видны в самом приложении. Можно сделать полу-прозрачный фон.

## Запуск
- Соберите и запустите приложение на устройстве.
- Введите OpenAI API Key в настройках приложения и сохраните.
- Нажмите «Начать трансляцию» → выберите `ScreenQABroadcast`.
- Откройте нужное приложение/страницу на устройстве. Расширение будет периодически распознавать текст, извлекать вопросы и получать ответы.
- Вернитесь в приложение, чтобы увидеть список ответов. Он обновляется автоматически.

## Примечания
- OCR: используем `Vision` (on-device). Языки: ru, en.
- Сеть в расширении: используется `URLSession` с тайм-аутами и простой обработкой ошибок.
- Производительность: в `SampleHandler` включена простая дросселяция – обработка раз в несколько секунд, чтобы не перегружать CPU/батарею. 