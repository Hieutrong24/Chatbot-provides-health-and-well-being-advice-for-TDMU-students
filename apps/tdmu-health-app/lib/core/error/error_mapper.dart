import 'exceptions.dart';
import 'failures.dart';

Failure mapError(Object error) {
  if (error is AppException) return Failure(error.message);
  return Failure(error.toString());
}
