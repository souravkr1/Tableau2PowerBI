import unittest
from unittest.mock import patch, MagicMock
from lambda_function import lambda_handler

class TestLambdaFunction(unittest.TestCase):

    @patch('lambda_function.some_dependency')
    def test_lambda_handler_success(self, mock_dependency):
        # Arrange
        event = {'key': 'value'}
        context = MagicMock()
        mock_dependency.return_value = {'statusCode': 200, 'body': 'expected_result'}

        # Act
        result = lambda_handler(event, context)

        # Assert
        self.assertEqual(result['statusCode'], 200)
        self.assertIn('body', result)
        mock_dependency.assert_called_once_with(event)

    @patch('lambda_function.some_dependency')
    def test_lambda_handler_failure(self, mock_dependency):
        # Arrange
        event = {'wrong_key': 'value'}
        context = MagicMock()
        mock_dependency.side_effect = Exception('error')

        # Act & Assert
        with self.assertRaises(Exception) as context_manager:
            lambda_handler(event, context)
        self.assertEqual(str(context_manager.exception), 'error')

if __name__ == '__main__':
    unittest.main()
