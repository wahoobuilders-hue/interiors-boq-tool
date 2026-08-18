import pandas as pd
from datetime import datetime
from typing import Dict, List, Optional
import json


class BOQCalculator:
    """
    Bill of Quantities Calculator for Interior Design Projects
    Handles material calculations, quantity estimation, and BOQ generation
    """
    
    def __init__(self, waste_factors: Dict[str, float] = None):
        """
        Initialize BOQ Calculator
        
        Args:
            waste_factors: Dictionary of waste percentages by category
                          Default: paint=1.10, tiles=1.05, flooring=1.08, wallpaper=1.15
        """
        self.items = []
        self.waste_factors = waste_factors or {
            'paint': 1.10,
            'tiles': 1.05,
            'flooring': 1.08,
            'wallpaper': 1.15,
            'default': 1.05
        }
        self.material_rates = {}
        
    def add_item(self, category: str, material: str, quantity: float, 
                 quantity_unit: str, unit_rate: float, description: str = "", 
                 waste_factor: Optional[float] = None):
        """
        Add an item to BOQ
        
        Args:
            category: Category (Flooring, Walls, Paint, etc.)
            material: Material name
            quantity: Calculated quantity
            quantity_unit: Unit (sqm, liter, pieces, etc.)
            unit_rate: Price per unit
            description: Item description
            waste_factor: Custom waste factor (uses category default if not provided)
        """
        if waste_factor is None:
            waste_factor = self.waste_factors.get(category.lower(), 1.05)
        
        total_quantity = quantity * waste_factor
        total_cost = total_quantity * unit_rate
        
        item = {
            'category': category,
            'material': material,
            'description': description,
            'base_quantity': quantity,
            'waste_factor': waste_factor,
            'total_quantity': round(total_quantity, 2),
            'quantity_unit': quantity_unit,
            'unit_rate': unit_rate,
            'total_cost': round(total_cost, 2),
            'date_added': datetime.now().strftime('%Y-%m-%d')
        }
        
        self.items.append(item)
        return item
    
    def calculate_paint(self, area_sqm: float, coats: int = 1, 
                       coverage_per_liter: float = 8.0) -> Dict:
        """
        Calculate paint requirement
        
        Args:
            area_sqm: Area to be painted in square meters
            coats: Number of coats required
            coverage_per_liter: Coverage rate (sqm per liter, default 8)
        
        Returns:
            Dict with quantity in liters
        """
        liters_needed = (area_sqm * coats) / coverage_per_liter
        return {
            'quantity': liters_needed,
            'unit': 'liter',
            'category': 'paint',
            'calculation': f"{area_sqm} sqm × {coats} coats ÷ {coverage_per_liter} sqm/L = {liters_needed:.2f}L"
        }
    
    def calculate_tiles(self, area_sqm: float, tile_size_sqm: float = 0.09) -> Dict:
        """
        Calculate tile requirement (e.g., 30×30cm = 0.09 sqm)
        
        Args:
            area_sqm: Area to be tiled in square meters
            tile_size_sqm: Size of single tile in square meters
        
        Returns:
            Dict with quantity in pieces
        """
        pieces_needed = area_sqm / tile_size_sqm
        return {
            'quantity': pieces_needed,
            'unit': 'pieces',
            'category': 'tiles',
            'calculation': f"{area_sqm} sqm ÷ {tile_size_sqm} sqm/tile = {pieces_needed:.0f} pieces"
        }
    
    def calculate_flooring(self, area_sqm: float, coverage_per_unit: float = 1.0) -> Dict:
        """
        Calculate flooring material requirement
        
        Args:
            area_sqm: Area to be covered in square meters
            coverage_per_unit: Coverage per unit (default 1 = directly in sqm)
        
        Returns:
            Dict with quantity needed
        """
        quantity_needed = area_sqm / coverage_per_unit
        return {
            'quantity': quantity_needed,
            'unit': 'sqm',
            'category': 'flooring',
            'calculation': f"{area_sqm} sqm ÷ {coverage_per_unit} coverage = {quantity_needed:.2f} sqm"
        }
    
    def calculate_wallpaper(self, wall_height: float, wall_perimeter: float, 
                           roll_coverage: float = 5.0) -> Dict:
        """
        Calculate wallpaper requirement
        
        Args:
            wall_height: Height of walls in meters
            wall_perimeter: Perimeter of walls in meters
            roll_coverage: Coverage per roll in sqm (standard roll ≈ 5.3 sqm)
        
        Returns:
            Dict with number of rolls needed
        """
        area_needed = wall_height * wall_perimeter
        rolls_needed = area_needed / roll_coverage
        return {
            'quantity': rolls_needed,
            'unit': 'rolls',
            'category': 'wallpaper',
            'calculation': f"({wall_height}m × {wall_perimeter}m) ÷ {roll_coverage} sqm/roll = {rolls_needed:.2f} rolls"
        }
    
    def calculate_lighting(self, room_area_sqm: float, lighting_density: float = 20.0) -> Dict:
        """
        Calculate lighting fixture requirement
        
        Args:
            room_area_sqm: Room area in square meters
            lighting_density: Recommended spacing (sqm per fixture, default 20)
        
        Returns:
            Dict with number of fixtures needed
        """
        fixtures_needed = room_area_sqm / lighting_density
        return {
            'quantity': fixtures_needed,
            'unit': 'pieces',
            'category': 'lighting',
            'calculation': f"{room_area_sqm} sqm ÷ {lighting_density} sqm/fixture = {fixtures_needed:.0f} fixtures"
        }
    
    def generate_boq_dataframe(self) -> pd.DataFrame:
        """
        Generate BOQ as pandas DataFrame
        
        Returns:
            DataFrame with all BOQ items
        """
        if not self.items:
            return pd.DataFrame()
        
        return pd.DataFrame(self.items)
    
    def export_to_excel(self, filename: str = "boq_output.xlsx"):
        """
        Export BOQ to Excel file with formatting
        
        Args:
            filename: Output Excel filename
        """
        df = self.generate_boq_dataframe()
        
        if df.empty:
            print("No items to export. Add items first using add_item()")
            return
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='BOQ', index=False)
            
            # Add summary sheet
            summary_data = {
                'Metric': ['Total Items', 'Total Cost', 'Generated Date'],
                'Value': [
                    len(self.items),
                    f"₹{df['total_cost'].sum():,.2f}",
                    datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                ]
            }
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Add by-category summary
            category_summary = df.groupby('category').agg({
                'total_quantity': 'sum',
                'total_cost': 'sum'
            }).reset_index()
            category_summary.columns = ['Category', 'Total Quantity', 'Total Cost']
            category_summary.to_excel(writer, sheet_name='Category Summary', index=False)
        
        print(f"✅ BOQ exported to {filename}")
        return filename
    
    def export_to_csv(self, filename: str = "boq_output.csv"):
        """Export BOQ to CSV file"""
        df = self.generate_boq_dataframe()
        df.to_csv(filename, index=False)
        print(f"✅ BOQ exported to {filename}")
        return filename
    
    def get_summary(self) -> Dict:
        """
        Get BOQ summary statistics
        
        Returns:
            Dict with summary metrics
        """
        if not self.items:
            return {'total_items': 0, 'total_cost': 0}
        
        df = self.generate_boq_dataframe()
        
        return {
            'total_items': len(self.items),
            'total_cost': round(df['total_cost'].sum(), 2),
            'by_category': df.groupby('category')['total_cost'].sum().to_dict(),
            'by_material': df.groupby('material')['total_cost'].sum().to_dict(),
            'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def print_boq(self):
        """Print BOQ in formatted table"""
        df = self.generate_boq_dataframe()
        if df.empty:
            print("No items in BOQ. Add items using add_item()")
            return
        
        print("\n" + "="*100)
        print("BILL OF QUANTITIES (BOQ)".center(100))
        print("="*100 + "\n")
        
        for idx, row in df.iterrows():
            print(f"{idx+1}. {row['material']} ({row['category'].upper()})")
            print(f"   Description: {row['description']}")
            print(f"   Quantity: {row['base_quantity']} {row['quantity_unit']} (with {(row['waste_factor']-1)*100:.0f}% waste = {row['total_quantity']} {row['quantity_unit']})")
            print(f"   Rate: ₹{row['unit_rate']:,.2f} per {row['quantity_unit']}")
            print(f"   Total: ₹{row['total_cost']:,.2f}")
            print()
        
        print("="*100)
        summary = self.get_summary()
        print(f"TOTAL COST: ₹{summary['total_cost']:,.2f}".center(100))
        print("="*100 + "\n")
