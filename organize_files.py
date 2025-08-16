# organize_files_mac.py

import os
import datetime
import shutil

def organize_files_by_creation_date(target_directory):
    """
    指定されたディレクトリ内のファイルを、その作成日（YYYY-MM）ごとの
    フォルダに整理します。

    Args:
        target_directory (str): 整理したいファイルが含まれるフォルダのパス。
    """
    print(f"'{target_directory}' 内のファイルを整理します...")

    if not os.path.isdir(target_directory):
        print(f"エラー: 指定されたフォルダ '{target_directory}' が見つかりません。")
        return

    for filename in os.listdir(target_directory):
        source_path = os.path.join(target_directory, filename)

        if source_path == os.path.abspath(__file__):
            continue

        if os.path.isfile(source_path):
            try:
                # Macでより正確な作成日時(birthtime)を取得することを試みる
                try:
                    creation_timestamp = os.stat(source_path).st_birthtime
                except AttributeError:
                    # st_birthtimeが取得できない環境の場合は、ctimeをフォールバックとして使用
                    creation_timestamp = os.path.getctime(source_path)

                creation_date = datetime.datetime.fromtimestamp(creation_timestamp)
                
                # フォルダ名を 'YYYY-MM' 形式で作成
                folder_name = creation_date.strftime("%Y-%m")
                
                destination_folder = os.path.join(target_directory, folder_name)
                
                # 移動先フォルダがなければ作成 (存在すれば何もしない)
                os.makedirs(destination_folder, exist_ok=True)
                
                destination_path = os.path.join(destination_folder, filename)
                
                # もし同じ名前のファイルが移動先に存在する場合はスキップする
                if os.path.exists(destination_path):
                    print(f"スキップ: '{filename}' は移動先に既に存在します。")
                    continue
                
                shutil.move(source_path, destination_path)
                print(f"移動: '{filename}' -> '{folder_name}' フォルダ")

            except Exception as e:
                print(f"エラー: '{filename}' の処理中に問題が発生しました - {e}")

    print("\n整理が完了しました。")

# --- メインの実行部分 ---
if __name__ == "__main__":
    target_folder = input("整理したいフォルダの絶対パスを入力してください: ")
    
    # 入力されたパスのチルダ(~)をホームディレクトリに展開する
    # 例: '~/Desktop' を '/Users/yourname/Desktop' に変換
    target_folder = os.path.expanduser(target_folder)

    organize_files_by_creation_date(target_folder)