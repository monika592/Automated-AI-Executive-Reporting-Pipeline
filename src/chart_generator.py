import matplotlib.pyplot as plt

def create_performance_chart(metrics, output_path="weekly_chart.png"):
    categories = list(metrics['category_breakdown'].keys())
    curr_vals = list(metrics['category_breakdown'].values())
    prev_vals = [metrics['prev_category_breakdown'][c] for c in categories]

    x = range(len(categories))
    width = 0.35

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar([i - width/2 for i in x], prev_vals, width, label='Previous Week', color='#B0BEC5')
    ax.bar([i + width/2 for i in x], curr_vals, width, label='Current Week', color='#1E88E5')

    ax.set_ylabel('Revenue ($)')
    ax.set_title('Week-over-Week Revenue by Category', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.legend()
    ax.grid(axis='y', linestyle='--', alpha=0.5)

    # Remove top and right borders for a modern look
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    return output_path
