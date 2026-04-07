import 'package:dio/dio.dart';

import '../../../../core/network/dio_client.dart';
import '../models/home_dashboard_model.dart';

class HomeRemoteDataSource {
  HomeRemoteDataSource({required DioClient dioClient}) : _dio = dioClient.dio;

  final Dio _dio;

  Future<HomeDashboardModel> getDashboard() async {
    try {
      final response = await _dio.get('/wellbeing/insights');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lấy dữ liệu tổng quan wellbeing.');
      }
      return HomeDashboardModel.fromJson(_asMap(body['data']));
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
    return 'Không thể lấy dữ liệu tổng quan wellbeing.';
  }
}
