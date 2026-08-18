# Interiors BOQ Tool

A comprehensive custom tool for **Bill of Quantities (BOQ) preparation** and **materials calculations** in interior design projects. Streamline your estimation process with automated calculations, reusable templates, and Claude AI-powered prompts.

## 📋 Overview

This tool is designed for interior design teams to:
- Calculate material quantities automatically
- Generate standardized BOQ documents
- Apply consistent unit rates and pricing
- Convert between measurement systems
- Organize and track project specifications

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pandas, openpyxl (for spreadsheet handling)
- Claude API key (optional, for AI-powered processing)

### Installation

```bash
git clone https://github.com/wahoobuilders-hue/interiors-boq-tool.git
cd interiors-boq-tool
pip install -r requirements.txt
```

### Basic Usage

```python
from boq_calculator import BOQCalculator

# Initialize calculator
calc = BOQCalculator()

# Add items with dimensions
calc.add_item(
    category="Flooring",
    material="Ceramic Tiles",
    dimensions={"length": 10, "width": 8, "unit": "m"},
    unit_rate=500,  # per sqm
    quantity_unit="sqm"
)

# Generate BOQ
boq = calc.generate_boq()
boq.export_to_excel("project_boq.xlsx")
```

## 📁 Directory Structure

```
interiors-boq-tool/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── boq_calculator.py                  # Core BOQ calculation engine
├── material_database.py               # Material specs and rates
├── unit_converter.py                  # Unit conversion utilities
│
├── templates/
│   ├── boq_template.xlsx             # Excel BOQ template
│   ├── interior_specifications.xlsx   # Design spec template
│   └── material_rates.xlsx            # Material cost database
│
├── prompts/
│   ├── boq_extraction.md              # Claude prompt for data extraction
│   ├── material_calculation.md        # Material qty calculation prompts
│   ├── cost_estimation.md             # Pricing and costing prompts
│   └── boq_formatting.md              # BOQ output formatting prompts
│
├── examples/
│   ├── sample_project_1.xlsx          # Example project data
│   ├── sample_boq_output.xlsx         # Expected BOQ output
│   └── calculation_examples.py        # Python usage examples
│
└── docs/
    ├── MATERIAL_CALCULATIONS.md       # Detailed calculation methods
    ├── UNIT_CONVERSIONS.md            # Supported unit conversions
    ├── CLAUDE_INTEGRATION.md          # Using Claude API with tool
    └── TROUBLESHOOTING.md             # Common issues & solutions
```

## 🎯 Features

### 1. **Automated Material Calculations**
- Paint coverage calculations (with waste factor)
- Tile/flooring quantity calculations
- Wallpaper and upholstery requirements
- Lighting fixture counts
- Hardware and fitting quantities

### 2. **BOQ Generation**
- Standardized BOQ format
- Multiple export formats (Excel, PDF, CSV)
- Cost summaries and totals
- Category-wise breakdowns

### 3. **Unit Conversion**
- sqm ↔ sqft
- Linear meters ↔ feet/inches
- Liters ↔ gallons
- Automatic waste factor application

### 4. **Claude AI Integration**
- Extract quantities from design documents
- Auto-calculate based on specifications
- Generate BOQ summaries
- Cost optimization suggestions

### 5. **Material Database**
- Pre-loaded material rates
- Update costs easily
- Category-based organization
- Market rate tracking

## 📊 Material Calculation Methods

### Paint
```
Area (sqm) × Coats Required ÷ Coverage Rate (sqm/liter) × Waste Factor (1.1)
```

### Ceramic/Porcelain Tiles
```
Area (sqm) ÷ Tile Size (sqm per tile) × Waste Factor (1.05)
```

### Flooring (Wood/Laminate)
```
Area (sqm) ÷ Coverage per Unit × Waste Factor (1.08)
```

### Wallpaper
```
(Height × Perimeter) ÷ Roll Coverage × Waste Factor (1.15)
```

### Lighting
```
Room Area (sqm) ÷ Recommended Spacing × Fixtures Required
```

*See [MATERIAL_CALCULATIONS.md](docs/MATERIAL_CALCULATIONS.md) for detailed formulas.*

## 🤖 Using Claude Prompts

### Manual BOQ Preparation with Claude

Copy any prompt from `prompts/` folder and paste into Claude:

**Example: Material Quantity Extraction**
```
Room dimensions: 5m × 4m × 3m height
Wall finish: Ceramic tiles (300×600mm)
Floor: Wood laminate (1.2m × 0.2m planks)
Paint: 2 coats on ceiling

Calculate:
1. Tile quantity with 5% waste
2. Laminate planks needed with 8% waste
3. Paint liters required with 10% waste
```

### Claude API Integration

```python
import anthropic
from boq_calculator import BOQCalculator

client = anthropic.Anthropic()

# Send design specs to Claude
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[{
        "role": "user",
        "content": open("prompts/material_calculation.md").read() + "\n\n" + design_specs
    }]
)

# Parse Claude's response and feed into calculator
calc = BOQCalculator()
# ... add items based on Claude output
```

See [CLAUDE_INTEGRATION.md](docs/CLAUDE_INTEGRATION.md) for full examples.

## 📝 Example Workflow

### Step 1: Prepare Input Data
Use `templates/interior_specifications.xlsx` to document:
- Room dimensions
- Material types
- Finishes and colors
- Special requirements

### Step 2: Run Calculations
```bash
python calculate_boq.py --input project_specs.xlsx --output project_boq.xlsx
```

### Step 3: Review & Adjust
- Open generated BOQ in Excel
- Update unit rates from `material_rates.xlsx`
- Add contingencies or special items

### Step 4: Export & Share
- Export to PDF for stakeholders
- Generate cost summaries
- Create tender documents

## 💰 Material Rate Management

Update rates in `templates/material_rates.xlsx`:

| Material | Unit | Rate | Last Updated | Source |
|----------|------|------|--------------|--------|
| Ceramic Tiles 30×30cm | sqm | 450 | 2026-08-18 | Market |
| Emulsion Paint | liter | 300 | 2026-08-18 | Vendor |
| Wood Laminate | sqm | 1200 | 2026-08-18 | Supplier |

Rates update globally across all BOQ calculations.

## 🔧 Configuration

Edit `config.yaml` to customize:
```yaml
default_waste_factors:
  paint: 1.10
  tiles: 1.05
  flooring: 1.08
  wallpaper: 1.15

currency: "INR"
decimal_places: 2
export_format: "xlsx"
```

## 📚 Detailed Documentation

- **[MATERIAL_CALCULATIONS.md](docs/MATERIAL_CALCULATIONS.md)** - All calculation formulas with examples
- **[UNIT_CONVERSIONS.md](docs/UNIT_CONVERSIONS.md)** - Supported unit systems
- **[CLAUDE_INTEGRATION.md](docs/CLAUDE_INTEGRATION.md)** - AI integration guide
- **[TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)** - Common issues & fixes

## 📂 Templates & Prompts

### Templates (Ready to Use)
- `boq_template.xlsx` - Start your BOQ here
- `interior_specifications.xlsx` - Capture project details
- `material_rates.xlsx` - Maintain rate database

### Claude Prompts (Copy & Paste)
- `boq_extraction.md` - Extract data from documents
- `material_calculation.md` - Auto-calculate quantities
- `cost_estimation.md` - Generate pricing
- `boq_formatting.md` - Format final BOQ

## 🔄 Workflow Integration

Connect with your existing tools:

```
Design Drawings/Specs
        ↓
   [BOQ Tool]
        ↓
  Excel/PDF BOQ
        ↓
Quotation → Procurement → Billing
```

## 💡 Use Cases

1. **Project Estimation** - Prepare accurate cost estimates early
2. **Tender Preparation** - Generate competitive tenders with detailed BOQs
3. **Procurement** - Create vendor inquiries with precise quantities
4. **Billing** - Track and invoice based on actual consumption
5. **Reporting** - Analyze material costs and wastage

## 🤝 Contributing

Have a calculation or template to add? Submit a pull request!

### Areas for Contribution
- Additional material types
- New calculation methods
- Regional pricing databases
- Integration examples

## 📄 License

[Specify your license here]

## 📞 Support

For issues, questions, or feature requests:
- Create an issue on GitHub
- Check [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
- Review example projects in `examples/`

## 🗂️ Version History

- **v1.0.0** (2026-08-18) - Initial release
  - Core BOQ calculation engine
  - Material database
  - Excel export
  - Claude prompt templates

---

**Built for interiors professionals by wahoobuilders-hue** ✨
