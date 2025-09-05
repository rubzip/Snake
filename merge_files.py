import os
import argparse

def merge_files(input_path: str, output_file: str):
    with open(output_file, 'w', encoding='utf-8') as outfile:
        for root, dirs, files in os.walk(input_path):
            for filename in files:
                file_path = os.path.join(root, filename)
                outfile.write(f"\n--- FILE: {file_path} ---\n\n")
                try:
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        outfile.write(infile.read())
                except Exception as e:
                    outfile.write(f"[ERROR reading file: {e}]\n")
    print(f"Todos los archivos han sido combinados en {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Combina todos los archivos de una carpeta en uno solo.")
    parser.add_argument("path", help="Ruta de la carpeta a combinar")
    parser.add_argument("-o", "--output", default="output.txt", help="Archivo de salida (por defecto: output.txt)")
    args = parser.parse_args()

    merge_files(args.path, args.output)
