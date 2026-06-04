import sqlite3

conn = sqlite3.connect('project/src/project/university.db')
cur = conn.cursor()

def parse_input(user_input):
    cmd, *args = user_input.split()
    return cmd.lower(), *args

if __name__ == "__main__":
    
    try:
        
        while True:
            user_input = input("Enter command: ")
            command, *args = parse_input(user_input)
            
            if command == 'help':
                print('Available commands:\n',
                      'query <query_number>: Execute a specific query\n',
                      'exit or quit: Exit the program',)

            if command == "query":
                if args[0] == 'help':
                    print('Available queries:\n',
                        'query 1: 5 студентів за найбільшим середнім балом з усіх предметів,\n',
                        'query 2: Студент з найвищим середнім балом з предмету\n',
                        'query 3: Середній бал у групах з веб-дизайну\n',
                        'query 4: Середній бал у потоці\n',
                        'query 5: Предмети та їхні викладачі\n',
                        'query 6: Список студентів у первній групі\n',
                        'query 7: Список студентів з оцінками з певного предмета\n',
                        'query 8: Середній бал викладача зі свого предмета\n',
                        'query 9: Список предметів, які відвідує студент\n',
                        'query 10: Список предметів, які певному студенту читає певний викладач\n',
                        'query 11: Середній бал у групах з програмуванням Python\n',
                        'query 12: Оцінки студентів у первній групі з первного предмета на останньому заняття',
                    )

                elif args[0] == "1":
                    print('5 студентів за найбільшим середнім балом з усіх предметів\n', cur.execute(open("project/src/project/sql_queries/query_1.sql").read()).fetchall())
                
                elif args[0] == "2":
                    print('Студент з найвищим середнім балом з предмету\n', cur.execute(open("project/src/project/sql_queries/query_2.sql").read()).fetchall())  
                
                elif args[0] == "3":
                    print('Середній бал у групах з веб-дизайну\n', cur.execute(open("project/src/project/sql_queries/query_3.sql").read()).fetchall()) 

                elif args[0] == "4":
                    print('Середній бал у потоці\n', cur.execute(open("project/src/project/sql_queries/query_4.sql").read()).fetchall()) 

                elif args[0] == "5":
                    print('Предмети та їхні викладачі\n', cur.execute(open("project/src/project/sql_queries/query_5.sql").read()).fetchall()) 

                elif args[0] == "6":
                    print('Список студентів у первній групі\n', cur.execute(open("project/src/project/sql_queries/query_6.sql").read()).fetchall()) 
                
                elif args[0] == "7":
                    print('Список студентів з оцінками з певного предмета\n', cur.execute(open("project/src/project/sql_queries/query_7.sql").read()).fetchall())  

                elif args[0] == "8":
                    print('Середній бал викладача зі свого предмета\n', cur.execute(open("project/src/project/sql_queries/query_8.sql").read()).fetchall()) 

                elif args[0] == "9":
                    print('Список предметів, які відвідує студент\n', cur.execute(open("project/src/project/sql_queries/query_9.sql").read()).fetchall())  

                elif args[0] == "10":
                    print('Список предметів, які певному студенту читає певний викладач\n', cur.execute(open("project/src/project/sql_queries/query_10.sql").read()).fetchall()) 
                    
                elif args[0] == "11":
                    print('Середній бал студента у певного викладача\n', cur.execute(open("project/src/project/sql_queries/query_11.sql").read()).fetchall()) 
                    
                elif args[0] == "12":
                    print('Оцінки студентів у первній групі з первного предмета на останньому занятті\n', cur.execute(open("project/src/project/sql_queries/query_12.sql").read()).fetchall())   
                                                                                                        
                else:
                    print("Unknown query number. Please try again.")      
                
            elif command == "exit" or command == "quit":
                print("Exiting the program.")
                conn.commit()
                conn.close()
                break
            
            elif command == '':
                print('Write command. For more information write "help"')
                continue
            
            else: 
                print("Unknown command. Please try again. For more information write 'help'")

    except Exception:
        print(f"Write command. For more information write 'help'")
        conn.rollback()
        conn.close()

    