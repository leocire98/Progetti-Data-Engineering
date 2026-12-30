import pandas as pd
from pathlib import Path


def export_sheets_to_csv(excel_path, output_dir):

    excel_path = Path(excel_path)
    output_dir = Path(output_dir)

    # Crea la cartella di destinazione se non esiste
    output_dir.mkdir(parents=True, exist_ok=True)

    # Legge tutti i fogli del file Excel
    sheets = pd.read_excel(excel_path, sheet_name=None)

    for sheet_name, df in sheets.items():

        # Esporta ogni foglio in un CSV separato
        output_path = output_dir / f'{sheet_name}.csv'

        df.to_csv(
            output_path,
            index=False,
            encoding='utf-8-sig'
        )

        print(f'Esportato: {output_path}')


def main():

    excel_path = r'bookshop.xlsx'
    output_dir = r'tabelle csv'

    export_sheets_to_csv(excel_path, output_dir)


if __name__ == '__main__':
    main()