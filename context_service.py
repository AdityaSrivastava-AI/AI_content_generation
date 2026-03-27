import json


class ContextService:

    def __init__(self):
        pass

    def _parse_json_fields(self, record: dict):
        """
        Convert stringified JSON fields into dict
        """
        parsed_record = {}

        for key, value in record.items():
            if isinstance(value, str):
                try:
                    parsed_record[key] = json.loads(value)
                except:
                    parsed_record[key] = value
            else:
                parsed_record[key] = value

        return parsed_record

    def _clean_table_data(self, table_data: list):
        """
        Clean list of records from a table
        """
        cleaned = []

        for record in table_data:
            parsed = self._parse_json_fields(record)
            cleaned.append(parsed)

        return cleaned

    def build_context(self, analysis_data: dict):
        """
        Main function to build LLM-ready context
        """

        context = {}

        for table_name, records in analysis_data.items():

            if not records:
                continue  # skip empty tables

            cleaned_records = self._clean_table_data(records)

            context[table_name] = cleaned_records

        return context


    def build_llm_context(self, context: dict):
        """
        Convert cleaned context into LLM-optimized prompt"""

        final_context = ""

        # 🔹 Brand Foundation
        brand_data = context.get("analysis_brand_foundation", [])
        if brand_data:
           brand = brand_data[0]

           # Safe extraction
           values = brand.get("values") or []
           values = values[:3]
           value_names = [v.get("name", "") for v in values if isinstance(v, dict)]

           final_context += f""" 
           BRAND:
           {brand.get("brand_name", "")}

           PURPOSE:
           {brand.get("purpose", {}).get("purpose_statement", "")}

           CORE VALUES:
           {", ".join(value_names)}

           TONE:
           {brand.get("personality", {}).get("tone", "")}
           """
        # 🔹 Positioning
        positioning_data = context.get("analysis_brand_positioning", [])
        if positioning_data:
            pos = positioning_data[0]

            positioning = pos.get("positioning_statement", {})

            final_context += f"""
POSITIONING:
Target Audience: {positioning.get("target_audience", "")}
Offering: {positioning.get("offering", "")}
Differentiation: {positioning.get("differentiation", "")}
"""
        # 🔹 Proof (compressed)
        if positioning_data:
            proof = positioning_data[0].get("reason_to_believe", {}).get("performance_metrics", "")

            # 🔥 compress proof (important)
            proof = proof[:300].rsplit(" ",1)[0]  # limit size

            final_context += f"""
PROOF POINTS:
{proof}
"""
        # 🔹 Customer Insight (DYNAMIC)
        cx_data = context.get("analysis_customer_experience_1", [])
        if cx_data: 
            cx = cx_data[0].get("customer_journey", {})

            awareness = cx.get("awareness", {}).get("customer_actions", "")
            pain = cx.get("consideration", {}).get("friction_risks", "")

            final_context += f"""   
CUSTOMER INSIGHT:
Users: {awareness}
Pain Points: {pain}
"""
        return final_context.strip()  