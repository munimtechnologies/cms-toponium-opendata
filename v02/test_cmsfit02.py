# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""Tests for cmsfit02 0.2.0 (AMENDMENT-CMSTOPO-0.2). Need numpy + scipy and the pinned cmsfit.py
next to them (pin_code.py puts it there). Synthetic templates only; no data are read."""
import unittest

import cmsfit as c1
import cmsfit02 as c2

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


class Rules(unittest.TestCase):
    def test_frozen_core(self):
        self.assertEqual(c1.VERSION, "0.1.0")
        self.assertEqual(c2.NPAR2, 18)
        self.assertEqual(c2.PARS2[0], "mu")
        self.assertEqual(c2.PARS2[1:10], ["a%d" % m for m in range(9)])

    def test_mbin_is_m_major(self):
        mb = c2.mbin_index()
        self.assertEqual(len(mb), 36)
        self.assertEqual(mb[:5], [0, 0, 0, 0, 1])
        self.assertEqual(mb[-1], 8)

    def test_grades(self):
        self.assertEqual(c2.grade_r1(3.0), "SURVIVES")
        self.assertEqual(c2.grade_r1(2.99), "WEAK")
        self.assertEqual(c2.grade_r1(2.0), "WEAK")
        self.assertEqual(c2.grade_r1(1.99), "GONE")
        self.assertEqual(c2.grade_r3(1.0), "INFORMATIVE")
        self.assertEqual(c2.grade_r3(0.99), "UNINFORMATIVE")
        self.assertTrue(c2.gate_g3p([0.5, 1.0, 1.5]))
        self.assertFalse(c2.gate_g3p([0.49, 1.0]))


@unittest.skipIf(np is None, "numpy missing")
class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        mc, data = c1.synthetic_skims()
        cls.tpl = c1.build_templates(c1.merge_skims(mc + data))

    def test_equals_v01_when_all_a_equal(self):
        # v0.1: k * (T + mu1 S); M2 with every a = k and mu2 = k * mu1 must give the same nu.
        m1 = c1.Model(self.tpl, "singlet")
        m2 = c2.Model2(self.tpl, "singlet")
        rng = np.random.default_rng(3)
        for _ in range(5):
            x1 = np.zeros(c1.NPAR)
            x1[0], x1[1] = 7.0, 0.9
            x1[2:] = rng.uniform(-1.5, 1.5, c1.NPAR - 2)
            x2 = np.zeros(c2.NPAR2)
            x2[0] = x1[0] * x1[1]
            x2[1:c2.TH0] = x1[1]
            for p in c2.THETAS:
                x2[c2.IDX2[p]] = x1[c1.IDX[p]]
            np.testing.assert_allclose(m1.nu_jac(x1)[0], m2.nu_jac(x2)[0], rtol=1e-12)

    def test_jacobian_by_finite_differences(self):
        m2 = c2.Model2(self.tpl, "triplet")
        rng = np.random.default_rng(5)
        x = c2.start_point(6.0, 0.9)
        x[1:c2.TH0] = rng.uniform(0.8, 1.1, c2.NM)
        x[c2.TH0:] = rng.uniform(0.2, 1.0, len(c2.THETAS)) * rng.choice([-1, 1], len(c2.THETAS))
        nu, J = m2.nu_jac(x)
        for i in range(c2.NPAR2):
            h = 1e-6
            xp, xm = x.copy(), x.copy()
            xp[i] += h
            xm[i] -= h
            num = (m2.nu_jac(xp)[0] - m2.nu_jac(xm)[0]) / (2 * h)
            np.testing.assert_allclose(J[i], num, rtol=1e-5, atol=1e-5, err_msg=c2.PARS2[i])

    def test_nll_gradient(self):
        m2 = c2.Model2(self.tpl, "singlet")
        n = np.round(m2.asimov(5.0, 0.9))
        x = c2.start_point(4.0, 0.95)
        x[c2.TH0:] = 0.3
        v, g = m2.nll(x, n)
        for i in range(c2.NPAR2):
            h = 1e-6
            xp, xm = x.copy(), x.copy()
            xp[i] += h
            xm[i] -= h
            num = (m2.nll(xp, n)[0] - m2.nll(xm, n)[0]) / (2 * h)
            self.assertAlmostEqual(g[i], num, delta=1e-3 * max(1.0, abs(num)), msg=c2.PARS2[i])

    def test_asimov_recovers_injected_signal(self):
        m2 = c2.Model2(self.tpl, "singlet")
        n = m2.asimov(8.8)
        a = c2.analyse(m2, n, scan=False)
        self.assertAlmostEqual(a["mu_hat"], 8.8, delta=0.3)
        for v in a["a_sb"]:
            self.assertAlmostEqual(v, 1.0, delta=0.02)
        self.assertGreater(a["Z"], 0.0)

    def test_free_a_absorbs_a_pure_mass_shape_change(self):
        # Data = background-only simulation with each m(llbb) bin scaled differently and no signal:
        # M2 must not invent a signal (q0 ~ 0), because the a_m absorb any m(llbb) shape.
        m2 = c2.Model2(self.tpl, "singlet")
        scale = np.array([1.3, 1.1, 0.9, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1])[np.array(c2.mbin_index())]
        x = c2.start_point(0.0, 1.0)
        T_only = m2.nu_jac(x)[0] - m2.base.TW0 - m2.base.O0
        n = T_only * scale + m2.base.TW0 + m2.base.O0
        a = c2.analyse(m2, n, scan=False)
        self.assertLess(a["Z"], 0.05)


if __name__ == "__main__":
    unittest.main()
