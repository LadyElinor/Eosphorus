import unittest

from dependency_closure import inspect_dependencies


class DependencyClosureTests(unittest.TestCase):
    def test_direct_checks_do_not_cover_grandchild(self):
        r = inspect_dependencies(["a"], {"a": ("b",), "b": ("c",), "c": ()}, ["a", "b"])
        self.assertEqual(r.missing_verification, {"c"})
        self.assertFalse(r.complete)

    def test_absent_declaration_not_explicit_leaf(self):
        r = inspect_dependencies(["a"], {"a": ("b",)}, ["a", "b"])
        self.assertEqual(r.missing_declarations, {"b"})
        self.assertFalse(r.complete)
        self.assertTrue(inspect_dependencies(["a"], {"a": ("b",), "b": ()}, ["a", "b"]).complete)

    def test_cycle(self):
        g = {"a": ("b",), "b": ("a",)}
        self.assertTrue(inspect_dependencies(["a"], g, g).complete)
        self.assertFalse(inspect_dependencies(["a"], g, ["a"]).complete)

    def test_irrelevant_disconnected_node(self):
        r = inspect_dependencies(["a"], {"a": (), "z": ("unknown",)}, ["a"])
        self.assertTrue(r.complete)
        self.assertEqual(r.reached, {"a"})

    def test_diamond_and_multiple_roots(self):
        r = inspect_dependencies(["a", "d"], {"a": ("b", "c"), "b": ("d",), "c": ("d",), "d": ()}, ["a", "b", "c", "d"])
        self.assertTrue(r.complete)
        self.assertEqual(r.reached, {"a", "b", "c", "d"})

    def test_empty_scope_and_exact_keys(self):
        self.assertTrue(inspect_dependencies([], {}, []).complete)
        self.assertFalse(inspect_dependencies(["A"], {"a": ()}, ["A", "a"]).complete)

    def test_malformed(self):
        with self.assertRaises(ValueError):
            inspect_dependencies([" "], {}, [])
        with self.assertRaises(TypeError):
            inspect_dependencies("a", {"a": ()}, ["a"])
        with self.assertRaises(TypeError):
            inspect_dependencies(["a"], {"a": "b"}, ["a"])
        with self.assertRaises(ValueError):
            inspect_dependencies(["a"], {"a": ("",)}, ["a"])

    def test_all_three_node_graphs(self):
        names = ("a", "b", "c")
        for mask in range(512):
            graph = {a: tuple(b for j, b in enumerate(names) if mask & (1 << (3*i+j)))
                     for i, a in enumerate(names)}
            # Independent transitive closure by Boolean Floyd-Warshall,
            # including the length-zero path.
            reach = [[i == j or names[j] in graph[names[i]] for j in range(3)] for i in range(3)]
            for k in range(3):
                for i in range(3):
                    for j in range(3):
                        reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
            expected = {name for j, name in enumerate(names) if reach[0][j]}
            for bits in range(8):
                verified = {name for j, name in enumerate(names) if bits & (1 << j)}
                r = inspect_dependencies(["a"], graph, verified)
                self.assertEqual(r.reached, expected)
                self.assertEqual(r.missing_verification, expected - verified)
                self.assertEqual(r.missing_declarations, set())
                self.assertEqual(r.complete, expected <= verified)
