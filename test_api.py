import unittest
from unittest.mock import Mock, patch

from auxiliares.http import respuesta_exitosa
from negocio.negocio_comments import get_comment_by_id, post_comment
from negocio.negocio_albums import get_album_by_id
from negocio.negocio_photos import get_photo_by_id
from negocio.negocio_todos import get_todo_by_id
from negocio.negocio_users import get_user_by_id


class HttpAndCrudTests(unittest.TestCase):
    def test_accepts_all_2xx_statuses(self):
        for status in (200, 201, 204, 299):
            response = Mock(status_code=status)
            self.assertTrue(respuesta_exitosa(response))

    def test_rejects_error_statuses(self):
        for status in (199, 300, 404, 500):
            response = Mock(status_code=status)
            self.assertFalse(respuesta_exitosa(response))

    @patch("negocio.negocio_comments.solicitar")
    def test_comment_get_by_id_uses_resource_endpoint(self, solicitar):
        response = Mock(status_code=200)
        response.json.return_value = {"id": 1, "postId": 1}
        solicitar.return_value = response
        result = get_comment_by_id(1)
        self.assertEqual(result["id"], 1)
        solicitar.assert_called_once_with("GET", "https://jsonplaceholder.typicode.com/comments/1")

    @patch("negocio.negocio_comments.solicitar")
    def test_comment_post_uses_expected_payload(self, solicitar):
        response = Mock(status_code=201)
        response.json.return_value = {"id": 501}
        response.content = b"{}"
        solicitar.return_value = response
        post_comment(10, "Ana", "ana@example.com", "Comentario")
        solicitar.assert_called_once()
        args, kwargs = solicitar.call_args
        self.assertEqual(args[:2], ("POST", "https://jsonplaceholder.typicode.com/comments"))
        self.assertEqual(kwargs["json"]["postId"], 10)
        self.assertEqual(kwargs["json"]["email"], "ana@example.com")

    @patch("negocio.negocio_albums.solicitar")
    def test_album_endpoint(self, solicitar):
        response = Mock(status_code=200)
        response.json.return_value = {"id": 1}
        solicitar.return_value = response
        get_album_by_id(1)
        solicitar.assert_called_once_with("GET", "https://jsonplaceholder.typicode.com/albums/1")

    @patch("negocio.negocio_photos.solicitar")
    def test_photo_endpoint(self, solicitar):
        response = Mock(status_code=200)
        response.json.return_value = {"id": 1}
        solicitar.return_value = response
        get_photo_by_id(1)
        solicitar.assert_called_once_with("GET", "https://jsonplaceholder.typicode.com/photos/1")

    @patch("negocio.negocio_todos.solicitar")
    def test_todo_endpoint(self, solicitar):
        response = Mock(status_code=200)
        response.json.return_value = {"id": 1, "completed": False}
        solicitar.return_value = response
        get_todo_by_id(1)
        solicitar.assert_called_once_with("GET", "https://jsonplaceholder.typicode.com/todos/1")

    @patch("negocio.negocio_users.solicitar")
    def test_user_endpoint(self, solicitar):
        response = Mock(status_code=200)
        response.json.return_value = {"id": 1, "address": {}, "company": {}}
        solicitar.return_value = response
        get_user_by_id(1)
        solicitar.assert_called_once_with("GET", "https://jsonplaceholder.typicode.com/users/1")


if __name__ == "__main__":
    unittest.main()
