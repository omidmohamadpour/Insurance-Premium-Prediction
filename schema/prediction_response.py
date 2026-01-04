from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponce(BaseModel):
    
    'predicted_category':str = Field(
        ...,
        description='The prediction insurance premium category',
        example='High'
    )

    'confidence': float = Field(
        ...,
        description="Model's confidence score for predicted class range(rane: 0 to 100)",
        example=0.8432

    )

    'class_probabilities': Dict[str, float] = Field(
        ...,
        description='Probability distribution across all possible classes'
        example={'Low':0.01, 'Medium':0.15, 'High'=0.84}
    )