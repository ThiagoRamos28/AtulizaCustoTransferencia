# app/database.py
import cx_Oracle
import os
# IMPORTANTE: Apenas importamos config. NADA de ui.
from app.config import DB_CONFIG, CLIENTES_ALVO

class OracleManager:
    def __init__(self):
        self.user = DB_CONFIG["user"]
        self.password = DB_CONFIG["password"]
        self.host = DB_CONFIG["host"]
        self.port = DB_CONFIG["port"]
        self.service_name = DB_CONFIG["service_name"]
        self.client_path = DB_CONFIG["client_path"]
        self._inicializar_client()

    def _inicializar_client(self):
        if self.client_path and os.path.exists(self.client_path):
            try:
                cx_Oracle.init_oracle_client(lib_dir=self.client_path)
            except: pass

    def conectar(self):
        dsn_tns = cx_Oracle.makedsn(self.host, self.port, service_name=self.service_name)
        return cx_Oracle.connect(user=self.user, password=self.password, dsn=dsn_tns)

    def atualizar_custo(self, novo_tipo_custo):
        con = None
        cursor = None
        try:
            con = self.conectar()
            cursor = con.cursor()
            ids_str = ', '.join(map(str, CLIENTES_ALVO))
            sql = f"UPDATE PCCLIENT SET TIPOCUSTOTRANSF = :novo_custo WHERE CODCLI IN ({ids_str})"
            cursor.execute(sql, novo_custo=novo_tipo_custo)
            con.commit()
            return True, f"Sucesso! {cursor.rowcount} registros atualizados. Cliente(s): {CLIENTES_ALVO}"
        except Exception as e:
            return False, f"Erro: {e}"
        finally:
            if cursor: 
                try: cursor.close()
                except: pass
            if con: 
                try: con.close()
                except: pass