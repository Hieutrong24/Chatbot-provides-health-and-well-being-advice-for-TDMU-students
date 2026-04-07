import 'package:dio/dio.dart';

import '../../../../core/network/dio_client.dart';
import '../models/resource_model.dart';

class ResourceRemoteDataSource {
  ResourceRemoteDataSource({required DioClient dioClient}) : _dio = dioClient.dio;

  final Dio _dio;

  Future<List<ResourceModel>> getResources({String? query}) async {
    try {
      final response = await _dio.get(
        '/knowledge/articles',
        queryParameters: {
          if (query != null && query.trim().isNotEmpty) 'query': query.trim(),
        },
      );
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lấy danh sách tài nguyên.');
      }
      final data = _asMap(body['data']);
      final items = data['items'];
      if (items is! List) {
        return const <ResourceModel>[];
      }
      return items.map((item) => ResourceModel.fromJson(_asMap(item))).toList(growable: false);
    } on DioException catch (error) {
      throw Exception(_readableErrorMessage(error));
    }
  }

  Future<ResourceModel> getById(String id) async {
    try {
      final response = await _dio.get('/knowledge/articles/$id');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể lấy chi tiết tài nguyên.');
      }
      return ResourceModel.fromJson(_asMap(body['data']));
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
      return 'Không kết nối được kho tri thức từ API Gateway.';
    }
    final data = error.response?.data;
    if (data is Map && data['message'] != null) {
      return data['message'].toString();
    }
    return 'Không thể truy xuất tài nguyên.';
  }
}
