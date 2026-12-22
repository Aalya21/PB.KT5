import cv2

# Загружаем изображение
image = cv2.imread("cutee.jpg")

if image is None:
    print("Не удалось загрузить изображение!")
else:
    # Переводим изображение в оттенки серого
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Применяем размытие
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Находим границы изображения
    edges = cv2.Canny(blurred, 50, 150)

    # Находим все контуры
    contours, hierarchy = cv2.findContours(
        edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE
    )

    # Рисуем контуры зеленым цветом
    cv2.drawContours(image, contours, -1, (0, 255, 0), 2)

    # Сохраняем результат
    cv2.imwrite("result.jpg", image)

    print("Найдено контуров:", len(contours))
    print("Результат сохранен в result.jpg")
