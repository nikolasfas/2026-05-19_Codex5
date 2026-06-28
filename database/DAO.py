from database.DB_connect import DBConnect
from model.customer import Customer
from model.playlist import Playlist
from model.track import Track


class DAO():
    @staticmethod
    def getAllPlylists():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select *
                from playlist p """

        cursor.execute(query)
        res = []
        for row in cursor:
            res.append(Playlist(**row))

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getAllTracks(PlaylistId, S):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select t.TrackId , t.Name , t.Milliseconds , t.AlbumId , a.ArtistId , count(distinct i.CustomerId) as qClient
                    from invoice i , invoiceline i2 , track t , playlisttrack p , album a 
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId 
                    and t.TrackId = p.TrackId 
                    and t.AlbumId = a.AlbumId 
                    and p.PlaylistId =  %s
                    group by t.TrackId 
                    having count(distinct i.CustomerId) >= %s
                    """

        cursor.execute(query, (PlaylistId, S,))
        res = []
        for row in cursor:
            res.append(Track(**row))

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getClients4Track(TrackId):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select distinct i.CustomerId 
                    from invoice i , invoiceline i2 , track t
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId
                    and t.TrackId = %s
                                    """

        cursor.execute(query, (TrackId,))
        res = []
        for row in cursor:
            res.append(row["CustomerId"])

        cursor.close()
        conn.close()
        return res

