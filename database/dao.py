from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_magazzini():
        cnx = DBConnect.get_connection()
        lista_magazzini = []
        if cnx is None:
            print("Nessuna connessione al database")
            return None
        cursor = cnx.cursor()
        query = """SELECT * FROM magazzino"""
        try:
            cursor.execute(query)
            for row in cursor:
                magazzino = Magazzino(
                    id=row[0],
                    nome=row[1],
                    citta=row[2],
                    superficie=row[3],
                    capienza=row[4],
                    attivo=row[5]
                )
                lista_magazzini.append(magazzino)
        except Exception as e:
            print(f"Errore durante la query: {e}")
        finally:
            cursor.close()
            cnx.close()
        return lista_magazzini

    @staticmethod
    def get_rotte(year):
        cnx = DBConnect.get_connection()
        lista_rotte = []
        if cnx is None:
            print("Nessuna connessione al database")
            return None
        cursor = cnx.cursor()
        query = """SELECT * FROM rotta WHERE rotta.anno <= %s"""
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                rotta = Rotta(
                    id=row[0],
                    id_magazzino1=row[1],
                    id_magazzino2=row[2],
                    distanza=row[3],
                    tipo_strada=row[4],
                    durata=row[5],
                    anno=row[6]
                )
                lista_rotte.append(rotta)
        except Exception as e:
            print(f"Errore durante la query: {e}")
        finally:
            cursor.close()
            cnx.close()
        return lista_rotte
