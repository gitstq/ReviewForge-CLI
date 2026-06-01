#!/usr/bin/env python3
"""
ReviewForge-CLI 测试文件
ReviewForge-CLI Test Suite
"""

import unittest
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from reviewforge import (
    GLMClient,
    GitManager,
    CodeReviewer,
    ReviewComment,
    ReviewResult
)

class TestGLMClient(unittest.TestCase):
    """测试GLM客户端"""
    
    def setUp(self):
        self.client = GLMClient(api_key="")
    
    def test_rule_based_review_detects_password(self):
        """测试检测硬编码密码"""
        code = 'api_key = "sk-1234567890abcdef"'
        result = self.client._rule_based_review(code, "python")
        
        # 应该检测到安全问题
        self.assertTrue(len(result) > 0)
        self.assertTrue(any(c['category'] == 'security' for c in result))
    
    def test_rule_based_review_detects_eval(self):
        """测试检测eval使用"""
        code = 'result = eval(user_input)'
        result = self.client._rule_based_review(code, "python")
        
        # 应该检测到安全问题
        self.assertTrue(any(c['category'] == 'security' for c in result))
    
    def test_rule_based_review_detects_todo(self):
        """测试检测TODO"""
        code = '# TODO: Implement this feature'
        result = self.client._rule_based_review(code, "python")
        
        # 应该检测到待办事项
        self.assertTrue(len(result) > 0)

class TestGitManager(unittest.TestCase):
    """测试Git管理器"""
    
    def test_is_git_repo_current(self):
        """测试检查当前目录"""
        # 当前目录应该是Git仓库
        self.assertTrue(GitManager.is_git_repo())
    
    def test_is_git_repo_invalid(self):
        """测试无效路径"""
        self.assertFalse(GitManager.is_git_repo('/nonexistent/path'))

class TestCodeReviewer(unittest.TestCase):
    """测试代码审查器"""
    
    def setUp(self):
        self.reviewer = CodeReviewer(GLMClient())
    
    def test_get_language_python(self):
        """测试获取Python语言"""
        self.assertEqual(self.reviewer.get_language('test.py'), 'python')
    
    def test_get_language_javascript(self):
        """测试获取JavaScript语言"""
        self.assertEqual(self.reviewer.get_language('test.js'), 'javascript')
    
    def test_get_language_unknown(self):
        """测试未知语言"""
        self.assertEqual(self.reviewer.get_language('test.xyz'), 'unknown')
    
    def test_review_file(self):
        """测试文件审查"""
        code = '''
password = "hardcoded123"

def test():
    print("debug")
    # TODO: fix this
'''
        result = self.reviewer.review_file('test.py', code)
        
        self.assertEqual(result.file_path, 'test.py')
        self.assertGreater(result.total_lines, 0)
        self.assertGreaterEqual(len(result.comments), 3)  # password, print, TODO

class TestReviewComment(unittest.TestCase):
    """测试审查评论"""
    
    def test_create_comment(self):
        """测试创建评论"""
        comment = ReviewComment(
            file_path="test.py",
            line_number=10,
            severity="warning",
            category="style",
            message="Test message",
            suggestion="Test suggestion"
        )
        
        self.assertEqual(comment.file_path, "test.py")
        self.assertEqual(comment.line_number, 10)
        self.assertEqual(comment.severity, "warning")

if __name__ == '__main__':
    unittest.main()
