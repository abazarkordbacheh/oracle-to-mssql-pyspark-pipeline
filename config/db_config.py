import os
from dataclasses import dataclass

@dataclass(frozen=True)
class OracleConfig:
    host: str = os.getenv("ORACLE_HOST")
    port: int = int(os.getenv("ORACLE_PORT"))
    service_name: str = os.getenv("ORACLE_SERVICE")
    user: str = os.getenv("ORACLE_USER")
    password: str = os.getenv("ORACLE_PASSWORD")
    driver: str = "oracle.jdbc.driver.OracleDriver"

    @property
    def jdbc_url(self) -> str:
        return f"jdbc:oracle:thin:@//{self.host}:{self.port}/{self.service_name}"


@dataclass(frozen=True)
class MSSQLConfig:
    host: str = os.getenv("MSSQL_HOST", "localhost")
    port: int = int(os.getenv("MSSQL_PORT", 1433))
    database: str = os.getenv("MSSQL_DB", "ReportingDB")
    user: str = os.getenv("MSSQL_USER", "sa")
    password: str = os.getenv("MSSQL_PASSWORD", "*******")
    driver: str = "com.microsoft.sqlserver.jdbc.SQLServerDriver"

    @property
    def jdbc_url(self) -> str:
        # Microsoft Standard Connection String
        return f"jdbc:sqlserver://{self.host}:{self.port};databaseName={self.database};encrypt=false;"
