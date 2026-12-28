
import pyodbc
from util.property_util import PropertyUtil


class DBConnection:

    @staticmethod
    def get_connection():
        try:
            connection_string = PropertyUtil.get_property_string()

            connection = pyodbc.connect(
                connection_string,
                timeout=10
            )

            print("SmartHospital database connected successfully!")
            return connection

        except pyodbc.Error as error:
            raise ConnectionError(
                f"Unable to connect to SmartHospitalDB: {error}"
            ) from error


def get_connection():
    """Compatibility function for existing service modules."""
    return DBConnection.get_connection()
