from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models.user import UserModel
from schemas.user_schema import UserCreate
from core.security import get_password_hash

async def create_user(session: AsyncSession, user: UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = UserModel(email=user.email, hashed_password=hashed_password)
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user

async def get_user_by_email(session: AsyncSession, email: str):
    result = await session.execute(select(UserModel).filter(UserModel.email == email))
    return result.scalars().first()
