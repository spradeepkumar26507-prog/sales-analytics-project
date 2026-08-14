from pptx import Presentation
from pptx.util import Inches, Pt

# Create presentation
prs = Presentation()

# ------------------------------------------
# Helper function
# ------------------------------------------

def add_slide(title, content):
    slide = prs.slides.add_slide(prs.slide_layouts[1])

    slide.shapes.title.text = title

    text_box = slide.placeholders[1]
    text_box.text = content

    for paragraph in text_box.text_frame.paragraphs:
        paragraph.font.size = Pt(20)

    return slide


# ------------------------------------------
# Slide 1 - Title
# ------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[0])

slide.shapes.title.text = "Sales Performance Analysis"

slide.placeholders[1].text = (
    "Analytics Project & Portfolio\n"
    "Mission 4\n"
    "Sales Data Analysis"
)


# ------------------------------------------
# Slide 2 - Business Problem
# ------------------------------------------

add_slide(
    "Business Problem",
    """The objective of this project is to analyze sales data and identify important patterns in revenue, profitability, products, regions, and sales channels.

Main Business Question:

How can the company improve sales and profitability by identifying its best-performing products, regions, and sales channels?"""
)


# ------------------------------------------
# Slide 3 - Dataset & Methodology
# ------------------------------------------

add_slide(
    "Dataset & Methodology",
    """Dataset: Sales Data

Records: 100 orders
Columns: 14 original columns

Tools Used:
• Python
• Pandas
• Matplotlib
• Google Sheets
• GitHub

Process:
Data Cleaning → Analysis → Visualization → Insights → Recommendations"""
)


# ------------------------------------------
# Slide 4 - Key Performance Indicators
# ------------------------------------------

add_slide(
    "Key Performance Indicators",
    """Total Revenue: $137,348,768.31

Total Cost: $93,180,569.91

Total Profit: $44,168,198.40

Total Units Sold: 512,871

Total Orders: 100

Average Order Value: $1,373,487.68

Profit Margin: approximately 32.16%"""
)


# ------------------------------------------
# Slide 5 - Product Analysis
# ------------------------------------------

add_slide(
    "Product Performance",
    """Top Revenue Category:
Cosmetics — $36,601,509.60

Top Profit Category:
Cosmetics — $14,556,048.66

Lowest Revenue Category:
Fruits — $466,481.34

Insight:
Cosmetics is the strongest product category, while Fruits requires further investigation."""
)


# ------------------------------------------
# Slide 6 - Regional & Channel Analysis
# ------------------------------------------

add_slide(
    "Regional & Sales Channel Analysis",
    """Top Region:
Sub-Saharan Africa — $39,672,031.43

Second:
Europe — $33,368,932.11

Sales Channels:

Offline — $79,094,809.20
Online — $58,253,959.11

Insight:
Offline sales currently generate more revenue than online sales."""
)


# ------------------------------------------
# Slide 7 - Monthly Revenue
# ------------------------------------------

add_slide(
    "Monthly Revenue Analysis",
    """Highest Revenue Month:
February — $24,740,517.77

Second Highest:
November — $20,568,222.76

Insight:
Revenue varies considerably across months. The company should prepare inventory, staffing, and marketing resources for high-revenue periods."""
)


# ------------------------------------------
# Slide 8 - Recommendations
# ------------------------------------------

add_slide(
    "Recommendations & Conclusion",
    """Recommendations:

1. Increase investment in the Cosmetics category.
2. Strengthen business activities in Sub-Saharan Africa.
3. Improve online marketing and customer experience.
4. Investigate the low performance of Fruits.
5. Prepare additional resources during high-revenue months.

Conclusion:

The analysis identifies strong opportunities in Cosmetics and Sub-Saharan Africa while highlighting areas such as Fruits and online sales that could be improved through targeted business strategies."""
)


# ------------------------------------------
# Save presentation
# ------------------------------------------

prs.save("Mission4_Presentation.pptx")

print("Presentation created successfully!")
print("File: Mission4_Presentation.pptx")