from fastapi import FastAPI, HTTPException
import uvicorn

import api.multimeter
import api.multimeter_data

app = FastAPI(docs_url="/swagger")
app.include_router(api.multimeter.router)
app.include_router(api.multimeter_data.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)