from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem")



@_attrs_define
class GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem:
    """ 
        Attributes:
            month (datetime.date | Unset): First day of the month the numbers cover. Example: 2026-11-01.
            overall_issue_trip_rate (None | str | Unset): Share of the host's trips that had an issue (reservation issue,
                low rating or customer-service report) that month. Fraction 0–1 as a decimal string. Example: 0.0500.
            host_cancellation_rate (None | str | Unset): Share of the host's reservations the host cancelled that month.
                Fraction 0–1 as a decimal string. Example: 0.0000.
            cancellations_by_host (int | None | Unset): Number of reservations the host cancelled that month.
            trips_cs_report_high_severity (int | None | Unset): Number of the host's trips with a high-severity customer-
                service report that month.
            synced_at (datetime.datetime | None | Unset): When Repull last read this month from Airbnb.
     """

    month: datetime.date | Unset = UNSET
    overall_issue_trip_rate: None | str | Unset = UNSET
    host_cancellation_rate: None | str | Unset = UNSET
    cancellations_by_host: int | None | Unset = UNSET
    trips_cs_report_high_severity: int | None | Unset = UNSET
    synced_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        month: str | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.isoformat()

        overall_issue_trip_rate: None | str | Unset
        if isinstance(self.overall_issue_trip_rate, Unset):
            overall_issue_trip_rate = UNSET
        else:
            overall_issue_trip_rate = self.overall_issue_trip_rate

        host_cancellation_rate: None | str | Unset
        if isinstance(self.host_cancellation_rate, Unset):
            host_cancellation_rate = UNSET
        else:
            host_cancellation_rate = self.host_cancellation_rate

        cancellations_by_host: int | None | Unset
        if isinstance(self.cancellations_by_host, Unset):
            cancellations_by_host = UNSET
        else:
            cancellations_by_host = self.cancellations_by_host

        trips_cs_report_high_severity: int | None | Unset
        if isinstance(self.trips_cs_report_high_severity, Unset):
            trips_cs_report_high_severity = UNSET
        else:
            trips_cs_report_high_severity = self.trips_cs_report_high_severity

        synced_at: None | str | Unset
        if isinstance(self.synced_at, Unset):
            synced_at = UNSET
        elif isinstance(self.synced_at, datetime.datetime):
            synced_at = self.synced_at.isoformat()
        else:
            synced_at = self.synced_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if overall_issue_trip_rate is not UNSET:
            field_dict["overallIssueTripRate"] = overall_issue_trip_rate
        if host_cancellation_rate is not UNSET:
            field_dict["hostCancellationRate"] = host_cancellation_rate
        if cancellations_by_host is not UNSET:
            field_dict["cancellationsByHost"] = cancellations_by_host
        if trips_cs_report_high_severity is not UNSET:
            field_dict["tripsCsReportHighSeverity"] = trips_cs_report_high_severity
        if synced_at is not UNSET:
            field_dict["syncedAt"] = synced_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _month = d.pop("month", UNSET)
        month: datetime.date | Unset
        if isinstance(_month,  Unset):
            month = UNSET
        else:
            month = isoparse(_month).date()




        def _parse_overall_issue_trip_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overall_issue_trip_rate = _parse_overall_issue_trip_rate(d.pop("overallIssueTripRate", UNSET))


        def _parse_host_cancellation_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host_cancellation_rate = _parse_host_cancellation_rate(d.pop("hostCancellationRate", UNSET))


        def _parse_cancellations_by_host(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cancellations_by_host = _parse_cancellations_by_host(d.pop("cancellationsByHost", UNSET))


        def _parse_trips_cs_report_high_severity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        trips_cs_report_high_severity = _parse_trips_cs_report_high_severity(d.pop("tripsCsReportHighSeverity", UNSET))


        def _parse_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                synced_at_type_0 = isoparse(data)



                return synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        synced_at = _parse_synced_at(d.pop("syncedAt", UNSET))


        get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item = cls(
            month=month,
            overall_issue_trip_rate=overall_issue_trip_rate,
            host_cancellation_rate=host_cancellation_rate,
            cancellations_by_host=cancellations_by_host,
            trips_cs_report_high_severity=trips_cs_report_high_severity,
            synced_at=synced_at,
        )


        get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item.additional_properties = d
        return get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
