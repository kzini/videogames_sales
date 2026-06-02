import matplotlib.pyplot as plt
import numpy as np

from src.constants import region_info, font
from src.analytics import calculate_percentage_sales
from src.analytics import get_sales_by_platform_region

def shorten_title(title, max_length=40):
    if len(title) > max_length:
        return title[:max_length] + '...'
    return title


def plot_global_market_share_pie_chart(df):
	regions = [r for r in region_info if r != 'global_sales']
	total_sales = sum(df[r].sum() for r in regions)

	labels = [region_info[r]['region_name'] for r in regions]
	colors = [region_info[r]['color'] for r in regions]

	values = [
	    calculate_percentage_sales(df[r].sum(), total_sales)
	    for r in regions
	]

	fig, ax = plt.subplots(figsize=(3, 3))

	ax.pie(
	    values,
	    labels=labels,
	    colors=colors,
	    autopct='%1.1f%%',
	    startangle=140,
	    wedgeprops={'edgecolor': 'black'}
	)

	ax.set_title("Participação de mercado por região", fontdict=font)
	ax.axis('equal')

	return fig

def plot_region_market_share_pie_charts(df, gen, regions):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    fig, axes = plt.subplots(1, len(regions), figsize=(10, 4))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        total_region = df[region].sum()

        values = []
        labels = []
        colors = []

        for platform in gen:
            sales = get_sales_by_platform_region(df, platform, region)
            pct = calculate_percentage_sales(sales, total_region)

            values.append(pct)
            labels.append(gen[platform]['console_name'])
            colors.append(gen[platform]['color'])

        wedges, texts, autotexts = ax.pie(
            values,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=140,
            wedgeprops={'edgecolor': 'black'}
        )

        for t in texts:
            t.set_fontsize(9)

        for at in autotexts:
            at.set_fontsize(10)

        ax.set_title(region_info[region]['region_name'], fontsize=9)
        ax.axis('equal')

    plt.tight_layout()
    return fig

def plot_market_share_bar(df, gen, regions, region_info):
    platforms = list(gen.keys())

    x = np.arange(len(regions))
    width = 0.8 / len(platforms)

    fig, ax = plt.subplots(figsize=(6, 3))

    max_value = 0

    for i, platform in enumerate(platforms):
        values = []

        for region in regions:
            total = df[region].sum()
            sales = get_sales_by_platform_region(df, platform, region)
            pct = calculate_percentage_sales(sales, total)
            values.append(pct)

        bars = ax.bar(
            x + i * width,
            values,
            width,
            label=gen[platform]['console_name'],
            color=gen[platform]['color']
        )

        for bar in bars:
            height = bar.get_height()
            max_value = max(max_value, height)

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.1f}%",
                ha='center',
                va='bottom',
                fontsize=7
            )

    ax.set_xticks(x + width * (len(platforms) - 1) / 2)
    ax.set_xticklabels(
        [region_info[r]['region_name'] for r in regions],
        fontsize=8
    )

    ax.set_ylabel('% de mercado', fontsize=8)
    ax.set_title("Participação por plataforma e região", fontsize=9)

    ax.tick_params(axis='y', labelsize=7)
    ax.legend(fontsize=7)

    ax.set_ylim(0, max_value * 1.15)

    plt.tight_layout()
    return fig

def plot_region_market_share(df, gen, regions, region_info):
	if len(regions) <= 2:
	    return plot_region_market_share_pie_charts(df, gen, regions)
	else:
	    return plot_market_share_bar(df, gen, regions, region_info)

def plot_top_games_by_platform_region(df, platform, regions, gen, region_info):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    platform_df = df[df['platform'] == platform]

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        top_games = (
            platform_df.groupby('title')[region]
            .sum()
            .sort_values(ascending=True)
            .tail(10)
        )

        ax.barh(top_games.index, top_games.values,
                color=region_info[region]['color'])

        ax.set_title(region_info[region]['region_name'], fontsize=8)
        ax.set_xlabel("Milhões de cópias", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(top_games.values):
            ax.text(v, i, f"{v:.2f}", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_top_exclusives_by_platform_region(df, platform, regions, gen, region_info):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    df_platform = df[df['platform'] == platform]
    exclusives = df_platform[
        ~df_platform['title'].isin(
            df[df['platform'] != platform]['title']
        )
    ]

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        top_exclusives = (
            exclusives.groupby('title')[region]
            .sum()
            .sort_values(ascending=True)
            .tail(10)
        )

        ax.barh(
            top_exclusives.index,
            top_exclusives.values,
            color=region_info[region]['color']
        )

        ax.set_title(region_info[region]['region_name'], fontsize=8)
        ax.set_xlabel("Milhões de cópias", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(top_exclusives.values):
            ax.text(v, i, f"{v:.2f}", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_market_share_by_genre(df, regions, region_info):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        total = df[region].sum()

        genre_sales = (
            df.groupby('genre')[region]
            .sum()
        )

        market_share = (
            genre_sales / total * 100
        ).sort_values(ascending=True)

        ax.barh(
            market_share.index,
            market_share.values,
            color=region_info[region]['color']
        )

        ax.set_title(region_info[region]['region_name'], fontsize=8)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(market_share.values):
            ax.text(v, i, f"{v:.1f}%", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_top_genres_by_console_and_region(df, platform, regions, gen, region_info):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    df_platform = df[df['platform'] == platform]

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        top_genres = (
            df_platform.groupby('genre')[region]
            .sum()
            .sort_values(ascending=True)
            .tail(5)
        )

        ax.barh(
            top_genres.index,
            top_genres.values,
            color=region_info[region]['color']
        )

        ax.set_title(region_info[region]['region_name'], fontsize=8)
        ax.set_xlabel("Milhões de cópias", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(top_genres.values):
            ax.text(v, i, f"{v:.2f}", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_titles_by_genre(df, gen):
    import matplotlib.pyplot as plt

    consoles = list(gen.keys())

    fig_height = max(2.5, 1.8 * len(consoles))
    fig, axes = plt.subplots(len(consoles), 1, figsize=(5, fig_height))

    if len(consoles) == 1:
        axes = [axes]

    for ax, console in zip(axes, consoles):
        df_console = df[df['platform'] == console]

        counts = (
            df_console['genre']
            .value_counts()
            .sort_values(ascending=True)
        )

        ax.barh(
            counts.index,
            counts.values,
            color=gen[console]['color']
        )

        ax.set_title(gen[console]['console_name'], fontsize=8)
        ax.set_xlabel("Número de títulos", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(counts.values):
            ax.text(v, i, str(v), va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_top_titles_by_genre_region(df, genre, regions, region_info):
    import matplotlib.pyplot as plt

    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    df_genre = df[df['genre'] == genre]

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        top_titles = (
            df_genre.groupby('title')[region]
            .sum()
            .sort_values(ascending=True)
            .tail(10)
        )

        short_labels = [shorten_title(t) for t in top_titles.index]

        ax.barh(
            short_labels,
            top_titles.values,
            color=region_info[region]['color']
        )

        ax.set_title(region_info[region]['region_name'], fontsize=8)
        ax.set_xlabel("Milhões de cópias", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(top_titles.values):
            ax.text(v, i, f"{v:.2f}", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_top_publishers_by_region(df, regions, region_info):
    if isinstance(regions, str):
        regions = [regions]

    if not regions:
        raise ValueError("Lista de regiões vazia")

    fig_height = max(2.2, 1.8 * len(regions))
    fig, axes = plt.subplots(len(regions), 1, figsize=(5, fig_height))

    if len(regions) == 1:
        axes = [axes]

    for ax, region in zip(axes, regions):
        top_publishers = (
            df.groupby('publisher')[region]
            .sum()
            .sort_values(ascending=True)
            .tail(10)
        )

        ax.barh(
            top_publishers.index,
            top_publishers.values,
            color=region_info[region]['color']
        )

        ax.set_title(region_info[region]['region_name'], fontsize=8)
        ax.set_xlabel("Milhões de cópias", fontsize=7)

        ax.tick_params(axis='y', labelsize=6)
        ax.tick_params(axis='x', labelsize=7)

        for i, v in enumerate(top_publishers.values):
            ax.text(v, i, f"{v:.1f}", va='center', fontsize=7)

    plt.tight_layout()
    return fig

def plot_genres_count_by_publishers_global(df):
    top_publishers = (
        df.groupby('publisher')['global_sales']
        .sum()
        .sort_values(ascending=False)
        .head(15)
    )

    top_list = top_publishers.index.tolist()

    df_filtered = df[df['publisher'].isin(top_list)]

    genres_data = (
        df_filtered
        .groupby(['publisher', 'genre'])
        .size()
        .unstack(fill_value=0)
    )

    genres_data = genres_data.loc[top_list[::-1]]

    fig, ax = plt.subplots(figsize=(10, 6))

    genres_data.plot(
        kind='barh',
        stacked=True,
        ax=ax,
        colormap='tab20'
    )

    ax.legend(
    fontsize=8,
    title='Gênero',
    title_fontsize=8,
    loc='lower right'
)

    ax.set_title("Portfólio de gêneros por publisher", fontsize=11)
    ax.set_xlabel("Número de jogos", fontsize=9)
    ax.set_ylabel("Publisher", fontsize=9)

    ax.tick_params(axis='x', labelsize=8)
    ax.tick_params(axis='y', labelsize=8)

    plt.tight_layout()
    return fig


def plot_games_per_platform_year(df, gen):
    df_filtered = df[df['platform'].isin(gen.keys())]

    games_per_platform_year = (
        df_filtered
        .groupby(['year_of_release', 'platform'])
        .size()
        .unstack(fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    for platform in games_per_platform_year.columns:
        console_name = gen[platform]['console_name']
        color = gen[platform]['color']

        ax.plot(
            games_per_platform_year.index,
            games_per_platform_year[platform],
            label=console_name,
            color=color
        )

    ax.set_title("Número de jogos lançados por ano", fontdict=font, fontsize=14)
    ax.set_ylabel("Número de jogos", fontsize=9)

    ax.tick_params(axis='x', labelsize=9)
    ax.tick_params(axis='y', labelsize=9)

    ax.legend(title="Plataforma", fontsize=8, title_fontsize=9)

    plt.tight_layout()
    return fig