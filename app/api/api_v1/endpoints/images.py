from typing import Any
import os
import uuid
import json
from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, Form
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()

# Configuration pour l'upload
UPLOAD_DIRECTORY = "static/uploads/images"
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Créer le dossier d'upload s'il n'existe pas
os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)

def allowed_file(filename: str) -> bool:
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file: UploadFile) -> str:
    """Sauvegarde le fichier uploadé et retourne le chemin relatif"""
    if not allowed_file(file.filename):
        raise HTTPException(status_code=400, detail="Type de fichier non autorisé")
    
    # Générer un nom de fichier unique
    file_extension = file.filename.rsplit('.', 1)[1].lower()
    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIRECTORY, unique_filename)
    
    # Lire et sauvegarder le fichier
    content = file.file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="Fichier trop volumineux")
    
    with open(file_path, "wb") as buffer:
        buffer.write(content)
    
    return f"/{UPLOAD_DIRECTORY}/{unique_filename}"

def get_full_image_url(image_link: str) -> str:
    """Convertit le chemin relatif en URL complète"""
    if not image_link:
        return ""
    
    if image_link.startswith('http'):
        return image_link
    
    # Remplacez par votre URL de base
    BASE_URL = "http://localhost:8081"
    return f"{BASE_URL}{image_link}"

def parse_where_conditions(where_param: str):
    """Parse et formate correctement les conditions where"""
    if not where_param or where_param in ["[]", ""]:
        return []
    
    try:
        where_list = ast.literal_eval(where_param)
        
        if not isinstance(where_list, list):
            return []
        
        formatted_conditions = []
        for condition in where_list:
            # Si c'est une liste [key, operator, value]
            if isinstance(condition, list) and len(condition) >= 2:
                if len(condition) == 2:
                    # Format [key, value] - opérateur par défaut "="
                    key, value = condition
                    formatted_conditions.append({
                        "key": key,
                        "operator": "=",
                        "value": value
                    })
                elif len(condition) == 3:
                    # Format [key, operator, value]
                    key, operator, value = condition
                    formatted_conditions.append({
                        "key": key,
                        "operator": operator,
                        "value": value
                    })
            # Si c'est déjà un dictionnaire formaté correctement
            elif isinstance(condition, dict) and all(k in condition for k in ["key", "operator", "value"]):
                formatted_conditions.append(condition)
            # Si c'est un dictionnaire mais pas formaté correctement
            elif isinstance(condition, dict):
                # Essayer d'extraire les clés nécessaires
                key = condition.get("key") or condition.get("field")
                operator = condition.get("operator") or condition.get("op") or "="
                value = condition.get("value") or condition.get("val")
                
                if key is not None and value is not None:
                    formatted_conditions.append({
                        "key": key,
                        "operator": operator,
                        "value": value
                    })
        
        return formatted_conditions
        
    except Exception as e:
        print(f"Error parsing where conditions: {e}")
        return []

@router.get('/', response_model=schemas.ResponseImages)
def read_images(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        product_id: int = None,  # Nouveau paramètre direct
        db: Session = Depends(deps.get_db),
) -> Any:
    """
    Retrieve images.
    """
    # Parser les relations
    relations = []
    if relation is not None and relation != "" and relation != []:
        try:
            parsed_relations = ast.literal_eval(relation)
            if isinstance(parsed_relations, list):
                relations = parsed_relations
        except:
            relations = []

    # Gérer les conditions where - PRIORITÉ au product_id direct
    wheres = []
    
    if product_id is not None:
        # Utiliser le product_id direct s'il est fourni
        wheres = [{
            "key": "product_id",
            "operator": "=",
            "value": product_id
        }]
    else:
        # Sinon parser le paramètre where
        wheres = parse_where_conditions(where)

    print(f"Debug - Where conditions: {wheres}")  # Pour le debug

    try:
        images = crud.images.get_multi_where_array(
            db=db, relations=relations, skip=offset, limit=limit, where=wheres
        )
        count = crud.images.get_count_where_array(db=db, where=wheres)
        
        # Convertir les chemins en URLs complètes
        for image in images:
            if hasattr(image, 'image_link') and image.image_link:
                image.image_link = get_full_image_url(image.image_link)
        
        response = schemas.ResponseImages(**{'count': count, 'data': jsonable_encoder(images)})
        return response
        
    except Exception as e:
        print(f"Error in get_multi_where_array: {e}")
        raise HTTPException(status_code=500, detail=f"Error retrieving images: {str(e)}")


@router.post('/', response_model=schemas.Images)
def create_images(
        *,
        db: Session = Depends(deps.get_db),
        images_in: schemas.ImagesCreate,
) -> Any:
    """
    Create new images.
    """
    images = crud.images.create(db=db, obj_in=images_in)
    
    # Convertir le chemin en URL complète
    if hasattr(images, 'image_link') and images.image_link:
        images.image_link = get_full_image_url(images.image_link)
    
    return images


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Upload un fichier image
    """
    try:
        # Sauvegarder le fichier
        file_path = save_uploaded_file(file)
        full_url = get_full_image_url(file_path)
        
        return JSONResponse({
            "message": "Fichier uploadé avec succès",
            "file_path": file_path,
            "full_url": full_url,
            "filename": file.filename
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'upload: {str(e)}")


@router.post("/upload-and-create")
async def upload_and_create_image(
    file: UploadFile = File(...),
    product_id: int = Form(...),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Upload un fichier et crée directement l'entrée dans la table images
    """
    try:
        # Sauvegarder le fichier
        file_path = save_uploaded_file(file)
        full_url = get_full_image_url(file_path)
        
        # Créer l'entrée dans la table images
        image_data = schemas.ImagesCreate(
            image_link=file_path,
            product_id=product_id
        )
        
        image = crud.images.create(db=db, obj_in=image_data)
        
        # Convertir en URL complète pour la réponse
        image.image_link = full_url
        
        return JSONResponse({
            "message": "Image créée avec succès",
            "image": jsonable_encoder(image),
            "file_path": file_path,
            "full_url": full_url
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur: {str(e)}")


@router.put('/{images_id}', response_model=schemas.Images)
def update_images(
        *,
        db: Session = Depends(deps.get_db),
        images_id: int,
        images_in: schemas.ImagesUpdate,
) -> Any:
    """
    Update an images.
    """
    images = crud.images.get(db=db, id=images_id)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    images = crud.images.update(db=db, db_obj=images, obj_in=images_in)
    
    # Convertir le chemin en URL complète
    if hasattr(images, 'image_link') and images.image_link:
        images.image_link = get_full_image_url(images.image_link)
    
    return images


@router.get('/{images_id}', response_model=schemas.Images)
def read_image_detail( 
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        images_id: int,
) -> Any:
    """
    Get images by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
        try:
            relations += ast.literal_eval(relation)
        except:
            relations = []

    wheres = parse_where_conditions(where)

    images = crud.images.get(db=db, id=images_id, relations=relations, where=wheres)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    
    # Convertir le chemin en URL complète
    if hasattr(images, 'image_link') and images.image_link:
        images.image_link = get_full_image_url(images.image_link)
    
    return images


@router.delete('/{images_id}', response_model=schemas.Msg)
def delete_images(
        *,
        db: Session = Depends(deps.get_db),
        images_id: int,
) -> Any:
    """
    Delete an images.
    """
    images = crud.images.get(db=db, id=images_id)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    
    # Optionnel: Supprimer le fichier physique du serveur
    if hasattr(images, 'image_link') and images.image_link:
        try:
            file_path = images.image_link
            if file_path.startswith('/static/'):
                full_path = file_path[1:]  # Enlever le premier slash
                if os.path.exists(full_path):
                    os.remove(full_path)
        except Exception as e:
            print(f"Warning: Could not delete physical file: {e}")
    
    images = crud.images.remove(db=db, id=images_id)
    return schemas.Msg(msg='Images deleted successfully')


@router.post("/upload-multiple")
async def upload_multiple_files(
    files: list[UploadFile] = File(...),
    product_id: int = Form(None),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Upload multiple files and optionally create image entries
    """
    try:
        results = []
        
        for file in files:
            # Sauvegarder le fichier
            file_path = save_uploaded_file(file)
            full_url = get_full_image_url(file_path)
            
            result = {
                "filename": file.filename,
                "file_path": file_path,
                "full_url": full_url,
                "status": "success"
            }
            
            # Créer l'entrée dans la table images si product_id est fourni
            if product_id:
                try:
                    image_data = schemas.ImagesCreate(
                        image_link=file_path,
                        product_id=product_id
                    )
                    image = crud.images.create(db=db, obj_in=image_data)
                    image.image_link = full_url
                    result["image"] = jsonable_encoder(image)
                except Exception as e:
                    result["status"] = "error"
                    result["error"] = str(e)
            
            results.append(result)
        
        return JSONResponse({
            "message": "Upload multiple terminé",
            "results": results
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'upload multiple: {str(e)}")