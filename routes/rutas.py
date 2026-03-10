from fastapi import APIRouter, Path, Query, HTTPException

router = APIRouter()
@router.get("/")
def inicio(): 
    return {"Message": "Bienvenido a la Calculadora"}

# suma 
# http://localhost:8000/suma/10/5
@router.get("/suma/{num1}/{num2}")
def suma(
    num1: int = Path(..., ge=-100, le=100, description="primer numero"),
    num2: int = Path(..., ge=-100, le=100, description="segundo numero")
):
    return {"el resultado de la suma es ": num1 + num2}

# resta 
@router.get("/resta/{num1}/{num2}")
def resta(
    num1: int = Path(..., ge=-100, le=100, description="primer numero"),
    num2: int = Path(..., ge=-100, le=100, description="segundo numero")    
):
    return {"el resultado de la resta es ": num1 - num2}

# multiplicacion
@router.get("/multiplicacion/")
def multiplicacion (
    num1: int = Query(..., ge=-100, le=100, description="primer numero"),
    num2: int = Query(..., ge=-100, le=100, description="segundo numero")
):
    return {"el resultado de la multiplicacion es ": num1 * num2}

# division
@router.get("/division/")
def division (
    num1: int = Query(..., ge=-100, le=100, description="primer numero"),
    num2: int = Query(..., ge=-100, le=100, description="segundo numero")
):
    if num2 == 0:
        raise HTTPException (
            status_code=400,
            detail="No se puede dividir entre cero"
        )
    return {"el resultado de la division es ": num1 / num2  }
