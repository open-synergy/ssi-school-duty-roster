.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=================
School - Duty Log
=================

Daily duty log of a school. One duty day of one employee is one transaction: the duty
officer confirms the day with a note and the validator approves it, like an approved
time off request. When a duty roster is opened, this module creates one duty log for
each assigned employee and each working day of the assignment, taken from the attendance
schedule of the employee. Duty logs of days whose schedule is built later are created
automatically when the schedule is built. Cancelling or restarting the roster cancels
its unfinished duty logs. A duty log can also be created by hand, without a roster.


Work Instruction
================

* `Create Duty Log <docs/school_duty_log/index.html>`_
* `Edit Duty Log <docs/school_duty_log/index.html>`_
* `Delete Duty Log <docs/school_duty_log/index.html>`_
* `Confirm Duty Log <docs/school_duty_log/index.html>`_
* `Approve Duty Log <docs/school_duty_log/index.html>`_
* `Reject Duty Log <docs/school_duty_log/index.html>`_
* `Cancel Duty Log <docs/school_duty_log/index.html>`_
* `Restart Duty Log <docs/school_duty_log/index.html>`_
* `Reset Document Number - Duty Log <docs/school_duty_log/index.html>`_
* `Restart Approval Process - Duty Log <docs/school_duty_log/index.html>`_
* `Approve Duty Roster <docs/school_duty_roster/index.html>`_
* `Cancel Duty Roster <docs/school_duty_roster/index.html>`_


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-school-duty-roster
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *School - Duty Log*
6.  Install the module


Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/ssi-school-duty-roster/issues>`_. In case of trouble, please
check there if your issue has already been reported. If you spotted it first,
help us smash it by providing detailed and welcomed feedback.


Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
