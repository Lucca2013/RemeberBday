from datetime import datetime

class DateFormatter:
    @staticmethod
    def format_date(date_str):
        """Formata a data para o padrão DD/MM/YYYY"""
        date_str = date_str.strip()
        
        # Já está no formato correto: dd/mm/yyyy
        if "/" in date_str and len(date_str) == 10:
            return date_str
        
        # Formato: ddmmyyyy
        if date_str.isdigit() and len(date_str) == 8:
            return f"{date_str[0:2]}/{date_str[2:4]}/{date_str[4:8]}"
        
        return date_str
    
    @staticmethod
    def validate_date(date_str):
        """Valida se a data está no formato correto"""
        try:
            datetime.strptime(date_str, "%d/%m/%Y")
            return True
        except ValueError:
            return False
    
    @staticmethod
    def convert_to_short_format(date_str):
        """Converte DD/MM/YYYY para DD/MM/YY"""
        try:
            dt = datetime.strptime(date_str, "%d/%m/%Y")
            return dt.strftime("%d/%m/%y")
        except ValueError:
            return date_str