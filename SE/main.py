from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class ItemResponse(BaseModel):
    id: int
    title: str
    description: str

    class Config:
        from_attributes = True

# Simulated database table
DATABASE = [{"id": i, "title": f"Item {i}", "description": f"Desc {i}"} for i in range(1, 1001)]

@app.get(
    "/items", 
    response_model=List[ItemResponse], 
    status_code=status.HTTP_200_OK,
    summary="Get paginated items using cursor pagination"
)
def get_items(
    cursor: int = Query(0, description="The last item ID seen from the previous page"),
    limit: int = Query(10, le=100, description="Number of items to return (max 100)")
):
    """
    Fetches a slice of items efficiently using cursor-based pagination.
    Prevents deep offset scans on large tables.
    """
    # Filter items greater than the cursor id
    filtered_items = [item for item in DATABASE if item["id"] > cursor]
    
    # Take only up to the limit
    paginated_slice = filtered_items[:limit]
    
    if not paginated_slice and cursor > 0:
        # If cursor is past the end of the table, return empty list (200 OK) 
        # or a 404 depending on product requirements. Usually empty list is standard for feeds.
        return []
        
    return paginated_slice