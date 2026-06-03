import pymysql

try:
    # Сначала без указания базы
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password=''
    )
    print("✅ Подключение к серверу MySQL успешно!")
    
    # Показываем все базы
    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES")
    databases = cursor.fetchall()
    print("📁 Доступные базы данных:")
    for db in databases:
        print(f"  - {db[0]}")
    
    # Пробуем выбрать базу
    cursor.execute("USE furniture_store")
    print("✅ База furniture_store выбрана успешно!")
    
    conn.close()
    
except pymysql.Error as e:
    print(f"❌ Ошибка: {e}")