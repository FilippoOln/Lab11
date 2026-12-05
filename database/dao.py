from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_stazioni_collegate(anno):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("""SELECT DISTINCT s.*
                                  FROM stazione s, tratta t 
                                  WHERE (s.id=t.id_stazione1 or s.id=t.id_stazione2)
                                  AND t.anno <= %s""", (anno, ) )
                result = {}
                for row in cursor:
                    stazione = Stazione(**row)
                    result[stazione.id] = stazione
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_tratte_disponibili(anno):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("""SELECT DISTINCT
                                        LEAST(t.id_stazione1, t.id_stazione2) AS id_s1,
                                        GREATEST(t.id_stazione1, t.id_stazione2) AS id_s2                                        
                                  FROM tratta t
                                  WHERE t.anno <= %s""", (anno,))
                result = []
                for row in cursor:
                    result.append(row)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()




