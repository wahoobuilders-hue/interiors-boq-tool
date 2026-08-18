"""
Unit Converter for Interior Design BOQ
Converts between common measurement systems
"""

class UnitConverter:
    """Convert between different measurement units"""
    
    # Area conversions
    SQFT_TO_SQM = 0.092903
    SQM_TO_SQFT = 10.764
    
    # Length conversions
    METER_TO_FEET = 3.28084
    FEET_TO_METER = 0.3048
    INCH_TO_CM = 2.54
    CM_TO_INCH = 0.3937
    
    # Volume conversions
    LITER_TO_GALLON = 0.264172
    GALLON_TO_LITER = 3.78541
    
    @staticmethod
    def sqft_to_sqm(sqft: float) -> float:
        """Convert square feet to square meters"""
        return sqft * UnitConverter.SQFT_TO_SQM
    
    @staticmethod
    def sqm_to_sqft(sqm: float) -> float:
        """Convert square meters to square feet"""
        return sqm * UnitConverter.SQM_TO_SQFT
    
    @staticmethod
    def meters_to_feet(meters: float) -> float:
        """Convert meters to feet"""
        return meters * UnitConverter.METER_TO_FEET
    
    @staticmethod
    def feet_to_meters(feet: float) -> float:
        """Convert feet to meters"""
        return feet * UnitConverter.FEET_TO_METER
    
    @staticmethod
    def liter_to_gallon(liters: float) -> float:
        """Convert liters to gallons"""
        return liters * UnitConverter.LITER_TO_GALLON
    
    @staticmethod
    def gallon_to_liter(gallons: float) -> float:
        """Convert gallons to liters"""
        return gallons * UnitConverter.GALLON_TO_LITER
    
    @staticmethod
    def cm_to_inch(cm: float) -> float:
        """Convert centimeters to inches"""
        return cm * UnitConverter.CM_TO_INCH
    
    @staticmethod
    def inch_to_cm(inch: float) -> float:
        """Convert inches to centimeters"""
        return inch * UnitConverter.INCH_TO_CM
    
    @staticmethod
    def calculate_area_from_dimensions(length: float, width: float, 
                                       unit: str = "m") -> float:
        """
        Calculate area from length and width
        
        Args:
            length: Length value
            width: Width value
            unit: Unit type ('m' for meters, 'ft' for feet)
        
        Returns:
            Area in square meters
        """
        area = length * width
        if unit.lower() in ['ft', 'feet']:
            return UnitConverter.sqft_to_sqm(area)
        return area
    
    @staticmethod
    def convert_area(value: float, from_unit: str, to_unit: str) -> float:
        """
        Generic area conversion
        
        Args:
            value: Value to convert
            from_unit: Source unit ('sqm' or 'sqft')
            to_unit: Target unit ('sqm' or 'sqft')
        
        Returns:
            Converted value
        """
        if from_unit.lower() == to_unit.lower():
            return value
        
        if from_unit.lower() == 'sqft' and to_unit.lower() == 'sqm':
            return UnitConverter.sqft_to_sqm(value)
        elif from_unit.lower() == 'sqm' and to_unit.lower() == 'sqft':
            return UnitConverter.sqm_to_sqft(value)
        
        raise ValueError(f"Unsupported unit conversion: {from_unit} to {to_unit}")
    
    @staticmethod
    def convert_length(value: float, from_unit: str, to_unit: str) -> float:
        """
        Generic length conversion
        
        Args:
            value: Value to convert
            from_unit: Source unit ('m', 'ft', 'cm', 'inch')
            to_unit: Target unit
        
        Returns:
            Converted value
        """
        if from_unit.lower() == to_unit.lower():
            return value
        
        conversions = {
            ('m', 'ft'): lambda x: UnitConverter.meters_to_feet(x),
            ('ft', 'm'): lambda x: UnitConverter.feet_to_meters(x),
            ('cm', 'inch'): lambda x: UnitConverter.cm_to_inch(x),
            ('inch', 'cm'): lambda x: UnitConverter.inch_to_cm(x),
        }
        
        key = (from_unit.lower(), to_unit.lower())
        if key in conversions:
            return conversions[key](value)
        
        raise ValueError(f"Unsupported length conversion: {from_unit} to {to_unit}")
