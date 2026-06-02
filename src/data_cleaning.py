import pandas as pd


def remove_duplicates_per_platform(df, gen):
    df_clean = []
    
    for platform in gen:
        platform_data = df[df['platform'] == platform].copy()
        console_name = gen[platform]['console_name']
        
        print(f"\n{console_name}:")
        print(f"  Linhas antes: {len(platform_data)}")
        
        duplicates_before = platform_data.duplicated().sum()
        platform_data = platform_data.drop_duplicates(keep='first')
        duplicates_after = platform_data.duplicated().sum()
        
        print(f"  Duplicatas exatas removidas: {duplicates_before}")
        print(f"  Linhas depois: {len(platform_data)}")
        
        titulos_dups = platform_data['title'].duplicated().sum()
        if titulos_dups > 0:
            print(f"{titulos_dups} títulos ainda duplicados")
            dup_titles = platform_data[platform_data['title'].duplicated(keep=False)]['title'].unique()
            for title in dup_titles:
                print(f"    - {title}")
        
        df_clean.append(platform_data)
    
    resultado = pd.concat(df_clean, ignore_index=True)
    
    return resultado

def display_null(df):
    print("Valores nulos em: df_7th_gen\n")
    for col in df.columns.tolist():
        print(col, df[col].isnull().sum())
    print('\n')

def update_publisher(df, title, publisher):
    idx = df[df['title'] == title].index
    df.loc[idx, 'publisher'] = publisher

def update_year_of_release(df, year_dict):
    for title, year in year_dict.items():
        idx = df[df['title'] == title].index
        df.loc[idx, 'year_of_release'] = year

    print(f"Valores nulos restantes: {df['year_of_release'].isnull().sum()}")

