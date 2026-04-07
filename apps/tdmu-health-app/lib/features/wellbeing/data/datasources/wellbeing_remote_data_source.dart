import 'package:dio/dio.dart';

import '../../../../core/network/dio_client.dart';
import '../models/wellbeing_insight_model.dart';

class WellbeingRemoteDataSource {
  WellbeingRemoteDataSource({required DioClient dioClient}) : _dio = dioClient.dio;

  final Dio _dio;

  Future<WellbeingInsightModel?> getLatestInsight() async {
    try {
      final response = await _dio.get('/wellbeing/insights');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lấy insight wellbeing.');
      }
      final data = _asMap(body['data']);
      if (data.isEmpty) {
        return null;
      }
      return WellbeingInsightModel.fromJson(data);
    } on DioException catch (error) {
      throw Exception(_readableErrorMessage(error));
    }
  }

  Map<String, dynamic> _asMap(Object? value) {
    if (value is Map<String, dynamic>) {
      return value;
    }
    if (value is Map) {
      return value.map((key, value) => MapEntry(key.toString(), value));
    }
    return <String, dynamic>{};
  }

  String _readableErrorMessage(DioException error) {
    if (error.type == DioExceptionType.connectionError ||
        error.type == DioExceptionType.connectionTimeout ||
        error.type == DioExceptionType.receiveTimeout ||
        error.type == DioExceptionType.sendTimeout) {
      return 'Không kết nối được wellbeing insight từ API Gateway.';
    }
    final data = error.response?.data;
    if (data is Map && data['message'] != null) {
      return data['message'].toString();
    }
    return 'Không thể lấy insight wellbeing.';
  }
}
