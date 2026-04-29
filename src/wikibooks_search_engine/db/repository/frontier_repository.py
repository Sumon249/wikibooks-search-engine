from db.session import SessionLocal
from db.models.frontier import Frontier

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

class FrontierRepository:
    def add_frontier(self, url: str, normalized_url: str, depth: int):
        url_obj = Frontier(url=url, normalized_url=normalized_url, depth=depth)
        with SessionLocal() as session:
            try:
                session.add(url_obj)
                session.commit()
                session.refresh(url_obj)
            except IntegrityError:
                session.rollback()
        

    def view_frontier(self):
        with SessionLocal() as session:
            result =  session.execute(select(Frontier))
            for url in result.scalars():
                print(url.normalized_url)


 